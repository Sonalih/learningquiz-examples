package com.learningquiz.lunchbox.order;

import java.time.Duration;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.resilience.annotation.ConcurrencyLimit;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;

/** Talks to the delivery service. */
@Component
public class DeliveryClient {

    public record DeliveryRequest(long orderId, String item) {
    }

    public record Delivery(long orderId, String rider, int etaMinutes) {
    }

    private final RestClient rest;

    public DeliveryClient(@Value("${lunchbox.delivery-url}") String deliveryUrl,
                          @Value("${lunchbox.timeout-ms:1000}") long timeoutMs) {
        this.rest = HttpClients.restClient(deliveryUrl, Duration.ofMillis(timeoutMs));
    }

    /** At most 4 calls at once: at lunchtime we must not flood the delivery service. */
    @ConcurrencyLimit(4)
    public Delivery book(long orderId, String item) {
        return rest.post().uri("/deliveries").body(new DeliveryRequest(orderId, item))
                .retrieve().body(Delivery.class);
    }
}
