package com.learningquiz.lunchbox.order;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.stereotype.Component;

import software.amazon.awssdk.services.sqs.SqsClient;

/**
 * Tells the rest of the system "an order was placed" through an SQS queue.
 * Only created when lunchbox.queue-url is set, as it is on AWS.
 * Locally, without a queue, the order service works exactly as before.
 */
@Component
@ConditionalOnProperty("lunchbox.queue-url")
public class OrderEvents {

    private final SqsClient sqs = SqsClient.create();  // region and credentials come from the task's role
    private final String queueUrl;

    public OrderEvents(@Value("${lunchbox.queue-url}") String queueUrl) {
        this.queueUrl = queueUrl;
    }

    public void orderPlaced(LunchOrder order) {
        String json = String.format("{\"orderId\":%d,\"item\":\"%s\",\"quantity\":%d}",
                order.getId(), order.getItem(), order.getQuantity());
        sqs.sendMessage(b -> b.queueUrl(queueUrl).messageBody(json));
    }
}
