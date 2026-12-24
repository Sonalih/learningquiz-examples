package com.learningquiz.lunchbox.kafka;

import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;

import org.apache.kafka.clients.consumer.ConsumerRecord;
import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Component;

/** The consumers: the kitchen cooks orders, the night manager reads the dead letters. */
@Component
public class Kitchen {

    private final List<String> cooked = new CopyOnWriteArrayList<>();
    private final List<String> deadLetters = new CopyOnWriteArrayList<>();

    @KafkaListener(topics = KafkaConfig.ORDERS, groupId = "kitchen")
    public void cook(ConsumerRecord<String, String> order) {
        String[] parts = order.value().split(",");
        if (parts.length != 3 || parts[1].equals("mystery-meal")) {
            System.out.println("kitchen !! cannot cook " + order.value() + ", throwing an error");
            throw new IllegalArgumentException("Unknown dish in order " + order.value());
        }
        cooked.add(order.value());
        System.out.printf("kitchen <- cooked %s (partition %d, offset %d)%n",
                order.value(), order.partition(), order.offset());
    }

    @KafkaListener(topics = KafkaConfig.DEAD_LETTERS, groupId = "night-manager")
    public void deadLetter(ConsumerRecord<String, String> order) {
        deadLetters.add(order.value());
        System.out.println("manager <- dead letter to check by hand: " + order.value());
    }

    public List<String> cooked() {
        return cooked;
    }

    public List<String> deadLetters() {
        return deadLetters;
    }
}
