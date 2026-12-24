import com.sun.net.httpserver.HttpServer;
import java.net.InetSocketAddress;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.net.http.HttpResponse.BodyHandlers;
import java.nio.charset.StandardCharsets;

public class Demo {
    public static void main(String[] args) throws Exception {
        // a tiny local server, so this program needs no internet
        HttpServer server = HttpServer.create(new InetSocketAddress("localhost", 0), 0);
        server.createContext("/hello", exchange -> {
            byte[] body = "Hello from the server".getBytes(StandardCharsets.UTF_8);
            exchange.sendResponseHeaders(200, body.length);
            exchange.getResponseBody().write(body);
            exchange.close();
        });
        server.start();
        String base = "http://localhost:" + server.getAddress().getPort();

        HttpClient client = HttpClient.newHttpClient();
        HttpRequest request = HttpRequest.newBuilder(URI.create(base + "/hello")).build();
        var calls = java.util.List.of(
                client.sendAsync(request, BodyHandlers.ofString()),
                client.sendAsync(request, BodyHandlers.ofString()),
                client.sendAsync(request, BodyHandlers.ofString()));
        for (var call : calls) {
            HttpResponse<String> response = call.join();
            System.out.println(response.statusCode() + " " + response.body());
        }

        server.stop(0);
    }
}

// requires Java 11
