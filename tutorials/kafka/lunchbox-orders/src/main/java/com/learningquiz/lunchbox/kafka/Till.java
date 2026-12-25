package com.learningquiz.lunchbox.kafka;

import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.kafka.support.SendResult;
import org.springframework.stereotype.Component;

/** The producer. Orders are plain text: "orderId,item,quantity". */
@Component
public class Till {

    private final KafkaTemplate<String, String> kafka;

    public Till(KafkaTemplate<String, String> kafka) {
        this.kafka = kafka;
    }

    /**
     * The key is the customer: Kafka sends every message with the same key to the same
     * partition, so one customer's orders are always cooked in the order they were placed.
     */
    public SendResult<String, String> send(String customer, String orderId, String item, int quantity) throws Exception {
        String value = orderId + "," + item + "," + quantity;
        SendResult<String, String> result = kafka.send(KafkaConfig.ORDERS, customer, value).get();
        System.out.printf("till    -> %s (key %s) went to partition %d, offset %d%n", value, customer,
                result.getRecordMetadata().partition(), result.getRecordMetadata().offset());
        return result;
    }
}
