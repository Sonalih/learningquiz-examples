package com.learningquiz.lunchbox.order;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.resilience.annotation.EnableResilientMethods;

/**
 * Order service: takes a lunch order, asks the menu service for the price,
 * asks the delivery service for a rider, and saves the order.
 * EnableResilientMethods switches on Spring's @Retryable and @ConcurrencyLimit.
 */
@SpringBootApplication
@EnableResilientMethods
public class OrderServiceApplication {
    public static void main(String[] args) {
        SpringApplication.run(OrderServiceApplication.class, args);
    }
}
