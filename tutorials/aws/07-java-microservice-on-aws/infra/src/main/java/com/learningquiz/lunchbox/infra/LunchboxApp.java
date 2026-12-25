package com.learningquiz.lunchbox.infra;

import software.amazon.awscdk.App;
import software.amazon.awscdk.StackProps;

/** Entry point: `cdk deploy` runs this to learn what to build. */
public class LunchboxApp {
    public static void main(String[] args) {
        App app = new App();
        new LunchboxStack(app, "Lunchbox", StackProps.builder()
                .description("TiffinTrack ordering: 3 Spring Boot services on ECS Fargate (learningquiz-examples)")
                .build());
        app.synth();
    }
}
