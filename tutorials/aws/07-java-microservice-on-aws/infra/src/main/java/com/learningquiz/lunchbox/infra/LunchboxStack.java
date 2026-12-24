package com.learningquiz.lunchbox.infra;

import java.nio.file.Path;
import java.util.List;
import java.util.Map;

import software.amazon.awscdk.CfnOutput;
import software.amazon.awscdk.Duration;
import software.amazon.awscdk.RemovalPolicy;
import software.amazon.awscdk.Stack;
import software.amazon.awscdk.StackProps;
import software.amazon.awscdk.services.applicationautoscaling.EnableScalingProps;
import software.amazon.awscdk.services.cloudwatch.Alarm;
import software.amazon.awscdk.services.cloudwatch.ComparisonOperator;
import software.amazon.awscdk.services.cloudwatch.MetricOptions;
import software.amazon.awscdk.services.cloudwatch.TreatMissingData;
import software.amazon.awscdk.services.ec2.InstanceClass;
import software.amazon.awscdk.services.ec2.InstanceSize;
import software.amazon.awscdk.services.ec2.InstanceType;
import software.amazon.awscdk.services.ec2.Port;
import software.amazon.awscdk.services.ec2.SubnetSelection;
import software.amazon.awscdk.services.ec2.SubnetType;
import software.amazon.awscdk.services.ec2.Vpc;
import software.amazon.awscdk.services.ecr.assets.Platform;
import software.amazon.awscdk.services.ecs.AssetImageProps;
import software.amazon.awscdk.services.ecs.AwsLogDriverProps;
import software.amazon.awscdk.services.ecs.CloudMapNamespaceOptions;
import software.amazon.awscdk.services.ecs.CloudMapOptions;
import software.amazon.awscdk.services.ecs.Cluster;
import software.amazon.awscdk.services.ecs.ContainerDefinitionOptions;
import software.amazon.awscdk.services.ecs.ContainerImage;
import software.amazon.awscdk.services.ecs.CpuUtilizationScalingProps;

import software.amazon.awscdk.services.ecs.FargateService;
import software.amazon.awscdk.services.ecs.FargateTaskDefinition;
import software.amazon.awscdk.services.ecs.LogDriver;
import software.amazon.awscdk.services.ecs.PortMapping;
import software.amazon.awscdk.services.ecs.Secret;
import software.amazon.awscdk.services.ecs.patterns.ApplicationLoadBalancedFargateService;
import software.amazon.awscdk.services.ecs.patterns.ApplicationLoadBalancedTaskImageOptions;
import software.amazon.awscdk.services.elasticloadbalancingv2.HealthCheck;
import software.amazon.awscdk.services.elasticloadbalancingv2.HttpCodeTarget;
import software.amazon.awscdk.services.rds.Credentials;
import software.amazon.awscdk.services.rds.DatabaseInstance;
import software.amazon.awscdk.services.rds.DatabaseInstanceEngine;
import software.amazon.awscdk.services.rds.PostgresEngineVersion;
import software.amazon.awscdk.services.rds.PostgresInstanceEngineProps;
import software.amazon.awscdk.services.sqs.DeadLetterQueue;
import software.amazon.awscdk.services.sqs.Queue;
import software.constructs.Construct;

/**
 * Everything TiffinTrack's ordering needs on AWS, written as Java.
 * Each block below is one step of session 7.
 */
public class LunchboxStack extends Stack {

    /** The Spring Boot project the images are built from. */
    static final String SERVICES = Path.of("..", "..", "..", "spring-boot", "lunchbox-microservices").toString();

    public LunchboxStack(Construct scope, String id, StackProps props) {
        super(scope, id, props);

        // Step 4: the network. 2 Availability Zones, public and private subnets, 1 NAT gateway (to save cost)
        Vpc vpc = Vpc.Builder.create(this, "Vpc").maxAzs(2).natGateways(1).build();

        // Step 5: an ECS cluster; services find each other by name, like menu.lunchbox.local
        Cluster cluster = Cluster.Builder.create(this, "Cluster").vpc(vpc)
                .defaultCloudMapNamespace(CloudMapNamespaceOptions.builder().name("lunchbox.local").build())
                .build();

        // Step 6: PostgreSQL in the private subnets; the password is generated into Secrets Manager
        DatabaseInstance db = DatabaseInstance.Builder.create(this, "OrdersDb")
                .engine(DatabaseInstanceEngine.postgres(PostgresInstanceEngineProps.builder()
                        .version(PostgresEngineVersion.VER_16).build()))
                .vpc(vpc)
                .vpcSubnets(SubnetSelection.builder().subnetType(SubnetType.PRIVATE_WITH_EGRESS).build())
                .instanceType(InstanceType.of(InstanceClass.BURSTABLE4_GRAVITON, InstanceSize.MICRO))
                .allocatedStorage(20)
                .databaseName("lunchbox")
                .credentials(Credentials.fromGeneratedSecret("lunchbox"))
                .backupRetention(Duration.days(1))
                .deletionProtection(false)              // a teaching stack: `cdk destroy` must remove it
                .removalPolicy(RemovalPolicy.DESTROY)
                .build();

        // Step 7: the "order placed" queue, with a dead-letter queue after 3 failed tries
        Queue deadLetters = Queue.Builder.create(this, "OrdersDlq").retentionPeriod(Duration.days(14)).build();
        Queue orderQueue = Queue.Builder.create(this, "OrdersQueue")
                .visibilityTimeout(Duration.seconds(30))
                .deadLetterQueue(DeadLetterQueue.builder().queue(deadLetters).maxReceiveCount(3).build())
                .build();

        // Step 5: menu and delivery run privately: nothing on the internet can call them
        FargateService menu = privateService(cluster, "menu-service", "menu", 8081, Map.of());
        FargateService delivery = privateService(cluster, "delivery-service", "delivery", 8083,
                Map.of("LUNCHBOX_QUEUEURL", orderQueue.getQueueUrl()));

        // Step 5: orders is the only public service, behind an Application Load Balancer
        ApplicationLoadBalancedFargateService orders = ApplicationLoadBalancedFargateService.Builder
                .create(this, "Orders")
                .cluster(cluster).cpu(512).memoryLimitMiB(1024).desiredCount(2).publicLoadBalancer(true)
                .taskImageOptions(ApplicationLoadBalancedTaskImageOptions.builder()
                        .image(image("order-service"))
                        .containerPort(8080)
                        .environment(Map.of(
                                "LUNCHBOX_MENUURL", "http://menu.lunchbox.local:8081",
                                "LUNCHBOX_DELIVERYURL", "http://delivery.lunchbox.local:8083",
                                "LUNCHBOX_QUEUEURL", orderQueue.getQueueUrl(),
                                "SPRING_DATASOURCE_URL", "jdbc:postgresql://" + db.getDbInstanceEndpointAddress()
                                        + ":" + db.getDbInstanceEndpointPort() + "/lunchbox",
                                "SPRING_JPA_HIBERNATE_DDL_AUTO", "update"))
                        .secrets(Map.of(
                                "SPRING_DATASOURCE_USERNAME", Secret.fromSecretsManager(db.getSecret(), "username"),
                                "SPRING_DATASOURCE_PASSWORD", Secret.fromSecretsManager(db.getSecret(), "password")))
                        .logDriver(LogDriver.awsLogs(AwsLogDriverProps.builder().streamPrefix("orders").build()))
                        .build())
                .build();

        // Step 8: the load balancer checks each container; a sick one is replaced on its own
        orders.getTargetGroup().configureHealthCheck(HealthCheck.builder()
                .path("/actuator/health").healthyHttpCodes("200").build());

        // Who may talk to whom (security groups), and who may use the queue (IAM)
        db.getConnections().allowDefaultPortFrom(orders.getService());
        menu.getConnections().allowFrom(orders.getService(), Port.tcp(8081));
        delivery.getConnections().allowFrom(orders.getService(), Port.tcp(8083));
        orderQueue.grantSendMessages(orders.getTaskDefinition().getTaskRole());
        orderQueue.grantConsumeMessages(delivery.getTaskDefinition().getTaskRole());

        // Session 4 again: 2 to 6 copies of orders, aiming for 60% CPU
        orders.getService().autoScaleTaskCount(EnableScalingProps.builder().minCapacity(2).maxCapacity(6).build())
                .scaleOnCpuUtilization("Cpu", CpuUtilizationScalingProps.builder().targetUtilizationPercent(60).build());

        // Step 8: alarm when the services answer with more than 5 server errors a minute, 3 minutes in a row
        Alarm.Builder.create(this, "Orders5xx")
                .metric(orders.getLoadBalancer().getMetrics().httpCodeTarget(HttpCodeTarget.TARGET_5XX_COUNT,
                        MetricOptions.builder().period(Duration.minutes(1)).statistic("Sum").build()))
                .threshold(5).evaluationPeriods(3)
                .comparisonOperator(ComparisonOperator.GREATER_THAN_THRESHOLD)
                .treatMissingData(TreatMissingData.NOT_BREACHING)
                .build();

        CfnOutput.Builder.create(this, "OrdersUrl")
                .value("http://" + orders.getLoadBalancer().getLoadBalancerDnsName()).build();
        CfnOutput.Builder.create(this, "DeadLetterQueue").value(deadLetters.getQueueName()).build();
    }

    /** Step 2 and 3: CDK builds the image from the Dockerfile and pushes it to ECR during `cdk deploy`. */
    static ContainerImage image(String service) {
        return ContainerImage.fromAsset(SERVICES, AssetImageProps.builder()
                .buildArgs(Map.of("SERVICE", service))
                .platform(Platform.LINUX_AMD64)
                .exclude(List.of("**/build", "**/.gradle"))
                .build());
    }

    private FargateService privateService(Cluster cluster, String service, String name, int port,
                                          Map<String, String> environment) {
        FargateTaskDefinition task = FargateTaskDefinition.Builder.create(this, name + "Task")
                .cpu(256).memoryLimitMiB(512).build();
        task.addContainer(name, ContainerDefinitionOptions.builder()
                .image(image(service))
                .portMappings(List.of(PortMapping.builder().containerPort(port).build()))
                .environment(environment)
                .logging(LogDriver.awsLogs(AwsLogDriverProps.builder().streamPrefix(name).build()))
                .build());
        return FargateService.Builder.create(this, name + "Service")
                .cluster(cluster).taskDefinition(task).desiredCount(1)
                .cloudMapOptions(CloudMapOptions.builder().name(name).build())
                .build();
    }
}
