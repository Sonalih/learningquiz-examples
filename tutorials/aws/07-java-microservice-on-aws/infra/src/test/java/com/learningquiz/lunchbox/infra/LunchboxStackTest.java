package com.learningquiz.lunchbox.infra;

import java.util.Map;

import org.junit.jupiter.api.Test;

import software.amazon.awscdk.App;
import software.amazon.awscdk.StackProps;
import software.amazon.awscdk.assertions.Match;
import software.amazon.awscdk.assertions.Template;

/**
 * Builds the CloudFormation template (no AWS account needed, nothing is deployed)
 * and checks it holds what session 7 promises.
 */
class LunchboxStackTest {

    private final Template template = Template.fromStack(new LunchboxStack(new App(), "Lunchbox", StackProps.builder().build()));

    @Test
    void whatGetsBuilt() {
        String[] types = {"AWS::EC2::VPC", "AWS::EC2::Subnet", "AWS::EC2::NatGateway", "AWS::ECS::Cluster",
                "AWS::ECS::Service", "AWS::ElasticLoadBalancingV2::LoadBalancer", "AWS::RDS::DBInstance",
                "AWS::SecretsManager::Secret", "AWS::SQS::Queue", "AWS::CloudWatch::Alarm",
                "AWS::ApplicationAutoScaling::ScalingPolicy"};
        System.out.println("Resources in the template:");
        for (String type : types) {
            System.out.printf("  %-44s %d%n", type, template.findResources(type).size());
        }
        template.resourceCountIs("AWS::ECS::Service", 3);
        template.resourceCountIs("AWS::SQS::Queue", 2);
        template.resourceCountIs("AWS::EC2::NatGateway", 1);
    }

    @Test
    void databaseIsPrivatePostgres() {
        template.hasResourceProperties("AWS::RDS::DBInstance", Map.of(
                "Engine", "postgres",
                "PubliclyAccessible", false,
                "DeletionProtection", false));
        System.out.println("Database: PostgreSQL, not public, removed by cdk destroy");
    }

    @Test
    void passwordComesFromSecretsManager() {
        template.hasResourceProperties("AWS::ECS::TaskDefinition", Map.of("ContainerDefinitions",
                Match.arrayWith(java.util.List.of(Match.objectLike(Map.of("Secrets", Match.arrayWith(
                        java.util.List.of(Match.objectLike(Map.of("Name", "SPRING_DATASOURCE_PASSWORD"))))))))));
        System.out.println("Orders gets SPRING_DATASOURCE_PASSWORD from Secrets Manager, not from the code");
    }

    @Test
    void ordersQueueHasADeadLetterQueue() {
        template.hasResourceProperties("AWS::SQS::Queue", Map.of("RedrivePolicy",
                Match.objectLike(Map.of("maxReceiveCount", 3))));
        System.out.println("Orders queue: after 3 failed tries a message moves to the dead-letter queue");
    }
}
