package com.learningquiz.lunchbox.order;

import java.time.Duration;
import java.util.Optional;
import java.util.concurrent.atomic.AtomicInteger;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.resilience.annotation.Retryable;
import org.springframework.stereotype.Component;
import org.springframework.web.client.HttpClientErrorException;
import org.springframework.web.client.HttpServerErrorException;
import org.springframework.web.client.ResourceAccessException;
import org.springframework.web.client.RestClient;

/** Talks to the menu service. */
@Component
public class MenuClient {

    public record MenuItem(String name, int pricePence, boolean available) {
    }

    private final RestClient rest;
    private final AtomicInteger attempts = new AtomicInteger();

    public MenuClient(@Value("${lunchbox.menu-url}") String menuUrl,
                      @Value("${lunchbox.timeout-ms:1000}") long timeoutMs) {
        this.rest = HttpClients.restClient(menuUrl, Duration.ofMillis(timeoutMs));
    }

    /**
     * Retried when the menu service is down, slow (timeout) or answers 5xx:
     * up to 2 more tries, waiting 100 ms then 200 ms.
     * A 404 is a real answer ("no such dish"), so it is never retried.
     */
    @Retryable(includes = {ResourceAccessException.class, HttpServerErrorException.class},
            maxRetries = 2, delay = 100, multiplier = 2)
    public Optional<MenuItem> find(String name) {
        int attempt = attempts.incrementAndGet();
        System.out.println("  menu call, attempt " + attempt + ": GET /menu/" + name);
        try {
            return Optional.ofNullable(rest.get().uri("/menu/{name}", name).retrieve().body(MenuItem.class));
        } catch (HttpClientErrorException.NotFound e) {
            return Optional.empty();
        }
    }

    /** How many calls were made since the last reset (used by the tests to show the retries). */
    public int attemptsSoFar() {
        return attempts.get();
    }

    public void resetAttempts() {
        attempts.set(0);
    }
}
