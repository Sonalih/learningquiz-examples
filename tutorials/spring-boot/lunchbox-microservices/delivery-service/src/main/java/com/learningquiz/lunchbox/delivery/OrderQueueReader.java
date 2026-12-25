package com.learningquiz.lunchbox.delivery;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.scheduling.annotation.EnableScheduling;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

import software.amazon.awssdk.services.sqs.SqsClient;
import software.amazon.awssdk.services.sqs.model.Message;

/**
 * Reads "order placed" messages from SQS, only when lunchbox.queue-url is set (on AWS).
 * A message is deleted only after it was handled; if handling fails it comes back,
 * and after 3 tries SQS moves it to the dead-letter queue.
 */
@Component
@EnableScheduling
@ConditionalOnProperty("lunchbox.queue-url")
public class OrderQueueReader {

    private final SqsClient sqs = SqsClient.create();
    private final String queueUrl;

    public OrderQueueReader(@Value("${lunchbox.queue-url}") String queueUrl) {
        this.queueUrl = queueUrl;
    }

    @Scheduled(fixedDelay = 1000)
    public void poll() {
        // Long polling: wait up to 10 s for messages instead of asking again and again
        for (Message m : sqs.receiveMessage(b -> b.queueUrl(queueUrl).maxNumberOfMessages(10).waitTimeSeconds(10))
                .messages()) {
            System.out.println("delivery: got from the queue " + m.body());
            sqs.deleteMessage(b -> b.queueUrl(queueUrl).receiptHandle(m.receiptHandle()));
        }
    }
}
