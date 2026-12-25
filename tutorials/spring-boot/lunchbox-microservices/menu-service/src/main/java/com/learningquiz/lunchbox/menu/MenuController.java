package com.learningquiz.lunchbox.menu;

import java.util.Collection;
import java.util.Map;
import java.util.TreeMap;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class MenuController {

    private final Map<String, MenuItem> menu = new TreeMap<>(Map.of(
            "falafel-wrap", new MenuItem("falafel-wrap", 650, true),
            "pad-thai", new MenuItem("pad-thai", 820, true),
            "jacket-potato", new MenuItem("jacket-potato", 540, false)));

    /** Set menu.slow-ms=3000 to act out the lunchtime rush, when this service gets slow. */
    @Value("${menu.slow-ms:0}")
    private long slowMs;

    @GetMapping("/menu")
    public Collection<MenuItem> all() {
        return menu.values();
    }

    @GetMapping("/menu/{name}")
    public ResponseEntity<MenuItem> one(@PathVariable String name) throws InterruptedException {
        if (slowMs > 0) {
            Thread.sleep(slowMs);
        }
        MenuItem item = menu.get(name);
        return item == null ? ResponseEntity.notFound().build() : ResponseEntity.ok(item);
    }
}
