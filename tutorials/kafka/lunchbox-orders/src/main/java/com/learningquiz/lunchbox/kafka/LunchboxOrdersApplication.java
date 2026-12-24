package com.learningquiz.lunchbox.kafka;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

/** The till publishes orders to Kafka; the kitchen reads them and cooks. */
@SpringBootApplication
public class LunchboxOrdersApplication {
    public static void main(String[] args) {
        SpringApplication.run(LunchboxOrdersApplication.class, args);
    }
}
