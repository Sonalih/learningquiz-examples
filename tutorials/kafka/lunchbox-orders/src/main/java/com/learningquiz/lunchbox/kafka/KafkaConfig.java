package com.learningquiz.lunchbox.kafka;

import org.apache.kafka.clients.admin.NewTopic;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.kafka.config.TopicBuilder;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.kafka.listener.DeadLetterPublishingRecoverer;
import org.springframework.kafka.listener.DefaultErrorHandler;
import org.springframework.util.backoff.FixedBackOff;

@Configuration
public class KafkaConfig {

    public static final String ORDERS = "orders";
    public static final String DEAD_LETTERS = "orders-dlt";

    /** 3 partitions: up to 3 kitchen workers can cook at the same time. */
    @Bean
    NewTopic orders() {
        return TopicBuilder.name(ORDERS).partitions(3).replicas(1).build();
    }

    @Bean
    NewTopic deadLetters() {
        return TopicBuilder.name(DEAD_LETTERS).partitions(3).replicas(1).build();
    }

    /**
     * The fix for "the orders that vanished": a failing order is retried twice,
     * 200 ms apart, and if it still fails it goes to orders-dlt instead of being lost.
     */
    @Bean
    DefaultErrorHandler errorHandler(KafkaTemplate<String, String> template) {
        return new DefaultErrorHandler(new DeadLetterPublishingRecoverer(template), new FixedBackOff(200L, 2L));
    }
}
