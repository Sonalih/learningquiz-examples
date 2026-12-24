package com.learningquiz.lunchbox.menu;

import static org.assertj.core.api.Assertions.assertThat;

import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.test.context.SpringBootTest;

@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
class MenuServiceTest {

    @Value("${local.server.port}")
    int port;

    private HttpResponse<String> get(String path) throws Exception {
        return HttpClient.newHttpClient().send(
                HttpRequest.newBuilder(URI.create("http://localhost:" + port + path)).build(),
                HttpResponse.BodyHandlers.ofString());
    }

    @Test
    void knownDishHasAPrice() throws Exception {
        HttpResponse<String> res = get("/menu/falafel-wrap");
        System.out.println("GET /menu/falafel-wrap -> " + res.statusCode() + " " + res.body());
        assertThat(res.statusCode()).isEqualTo(200);
        assertThat(res.body()).contains("\"pricePence\":650");
    }

    @Test
    void unknownDishIs404() throws Exception {
        HttpResponse<String> res = get("/menu/unicorn-pie");
        System.out.println("GET /menu/unicorn-pie -> " + res.statusCode());
        assertThat(res.statusCode()).isEqualTo(404);
    }

    @Test
    void healthIsUp() throws Exception {
        HttpResponse<String> res = get("/actuator/health");
        System.out.println("GET /actuator/health -> " + res.body());
        assertThat(res.body()).contains("UP");
    }
}
