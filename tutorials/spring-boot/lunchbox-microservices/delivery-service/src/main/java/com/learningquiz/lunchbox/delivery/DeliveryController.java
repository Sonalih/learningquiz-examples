package com.learningquiz.lunchbox.delivery;

import java.util.List;
import java.util.concurrent.atomic.AtomicInteger;

import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class DeliveryController {

    public record DeliveryRequest(long orderId, String item) {
    }

    public record Delivery(long orderId, String rider, int etaMinutes) {
    }

    private static final List<String> RIDERS = List.of("Sam", "Aisha", "Tomasz");
    private final AtomicInteger next = new AtomicInteger();

    @PostMapping("/deliveries")
    public Delivery book(@RequestBody DeliveryRequest request) {
        int n = next.getAndIncrement();
        return new Delivery(request.orderId(), RIDERS.get(n % RIDERS.size()), 20 + 5 * (n % 3));
    }
}
