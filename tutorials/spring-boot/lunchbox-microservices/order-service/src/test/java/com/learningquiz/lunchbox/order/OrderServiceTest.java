package com.learningquiz.lunchbox.order;

import static org.assertj.core.api.Assertions.assertThat;

import java.io.IOException;
import java.net.InetSocketAddress;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.atomic.AtomicInteger;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.context.DynamicPropertyRegistry;
import org.springframework.test.context.DynamicPropertySource;

import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;

/**
 * Starts the real order service, with small stand-in menu and delivery services
 * (plain JDK HTTP servers) so we can make the menu fail on purpose.
 */
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
class OrderServiceTest {

    /** How the stand-in menu behaves: "ok", "flaky" (fails twice, then works) or "down". */
    static volatile String menuMode = "ok";
    static final AtomicInteger menuHits = new AtomicInteger();
    static final HttpServer MENU = start(OrderServiceTest::menu);
    static final HttpServer DELIVERY = start(ex -> reply(ex, 200,
            "{\"orderId\":1,\"rider\":\"Aisha\",\"etaMinutes\":25}"));

    @DynamicPropertySource
    static void urls(DynamicPropertyRegistry registry) {
        registry.add("lunchbox.menu-url", () -> "http://localhost:" + MENU.getAddress().getPort());
        registry.add("lunchbox.delivery-url", () -> "http://localhost:" + DELIVERY.getAddress().getPort());
    }

    @Value("${local.server.port}")
    int port;

    @Autowired
    MenuClient menuClient;

    @BeforeEach
    void reset() {
        menuMode = "ok";
        menuHits.set(0);
        menuClient.resetAttempts();
    }

    @Test
    void happyLunch() throws Exception {
        story("1. A normal lunchtime order");
        HttpResponse<String> res = order("falafel-wrap", 2);
        assertThat(res.statusCode()).isEqualTo(201);
        assertThat(res.body()).contains("\"totalPence\":1300", "CONFIRMED", "Aisha");
    }

    @Test
    void flakyMenuIsRetried() throws Exception {
        story("2. The menu service fails twice, then recovers");
        menuMode = "flaky";
        HttpResponse<String> res = order("pad-thai", 1);
        System.out.println("  menu calls made: " + menuClient.attemptsSoFar());
        assertThat(res.statusCode()).isEqualTo(201);
        assertThat(menuClient.attemptsSoFar()).isEqualTo(3);
    }

    @Test
    void menuDownGivesAClearAnswer() throws Exception {
        story("3. The lunchtime outage: the menu service is down");
        menuMode = "down";
        long start = System.nanoTime();
        HttpResponse<String> res = order("pad-thai", 1);
        System.out.printf("  answered in %.1f s, after %d menu calls%n",
                (System.nanoTime() - start) / 1e9, menuClient.attemptsSoFar());
        assertThat(res.statusCode()).isEqualTo(503);
        assertThat(res.body()).contains("TRY_AGAIN");
        assertThat(menuClient.attemptsSoFar()).isEqualTo(3);
    }

    @Test
    void unknownDishIsNotRetried() throws Exception {
        story("4. A dish that is not on the menu (404 is an answer, so no retry)");
        HttpResponse<String> res = order("unicorn-pie", 1);
        assertThat(res.statusCode()).isEqualTo(404);
        assertThat(menuClient.attemptsSoFar()).isEqualTo(1);
    }

    @Test
    void soldOut() throws Exception {
        story("5. A dish that is sold out today");
        HttpResponse<String> res = order("jacket-potato", 1);
        assertThat(res.statusCode()).isEqualTo(409);
    }

    // ---- helpers

    private static void story(String title) {
        System.out.println();
        System.out.println("=== " + title);
    }

    private HttpResponse<String> order(String item, int quantity) throws Exception {
        String json = "{\"item\":\"" + item + "\",\"quantity\":" + quantity + "}";
        System.out.println("POST /orders " + json);
        HttpResponse<String> res = HttpClient.newHttpClient().send(
                HttpRequest.newBuilder(URI.create("http://localhost:" + port + "/orders"))
                        .header("Content-Type", "application/json")
                        .POST(HttpRequest.BodyPublishers.ofString(json)).build(),
                HttpResponse.BodyHandlers.ofString());
        System.out.println("-> " + res.statusCode() + " " + res.body());
        return res;
    }

    private static void menu(HttpExchange ex) throws IOException {
        int hit = menuHits.incrementAndGet();
        String path = ex.getRequestURI().getPath();
        if (menuMode.equals("down") || (menuMode.equals("flaky") && hit <= 2)) {
            reply(ex, 503, "{\"error\":\"kitchen tablet rebooting\"}");
        } else if (path.endsWith("/falafel-wrap")) {
            reply(ex, 200, "{\"name\":\"falafel-wrap\",\"pricePence\":650,\"available\":true}");
        } else if (path.endsWith("/pad-thai")) {
            reply(ex, 200, "{\"name\":\"pad-thai\",\"pricePence\":820,\"available\":true}");
        } else if (path.endsWith("/jacket-potato")) {
            reply(ex, 200, "{\"name\":\"jacket-potato\",\"pricePence\":540,\"available\":false}");
        } else {
            reply(ex, 404, "");
        }
    }

    private static void reply(HttpExchange ex, int status, String body) throws IOException {
        byte[] bytes = body.getBytes(StandardCharsets.UTF_8);
        ex.getResponseHeaders().add("Content-Type", "application/json");
        ex.sendResponseHeaders(status, bytes.length == 0 ? -1 : bytes.length);
        if (bytes.length > 0) {
            ex.getResponseBody().write(bytes);
        }
        ex.close();
    }

    private static HttpServer start(com.sun.net.httpserver.HttpHandler handler) {
        try {
            HttpServer server = HttpServer.create(new InetSocketAddress("localhost", 0), 0);
            server.createContext("/", handler);
            server.start();
            return server;
        } catch (IOException e) {
            throw new IllegalStateException(e);
        }
    }
}
