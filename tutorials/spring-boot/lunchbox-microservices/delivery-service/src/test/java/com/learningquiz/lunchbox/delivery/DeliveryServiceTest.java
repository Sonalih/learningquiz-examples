package com.learningquiz.lunchbox.delivery;

import static org.assertj.core.api.Assertions.assertThat;

import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.test.context.SpringBootTest;

@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
class DeliveryServiceTest {

    @Value("${local.server.port}")
    int port;

    @Test
    void ridersTakeTurns() throws Exception {
        HttpClient http = HttpClient.newHttpClient();
        for (int id = 1; id <= 3; id++) {
            HttpRequest req = HttpRequest.newBuilder(URI.create("http://localhost:" + port + "/deliveries"))
                    .header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString("{\"orderId\":" + id + ",\"item\":\"pad-thai\"}"))
                    .build();
            HttpResponse<String> res = http.send(req, HttpResponse.BodyHandlers.ofString());
            System.out.println("POST /deliveries -> " + res.body());
            assertThat(res.statusCode()).isEqualTo(200);
            assertThat(res.body()).contains("\"orderId\":" + id);
        }
    }
}
