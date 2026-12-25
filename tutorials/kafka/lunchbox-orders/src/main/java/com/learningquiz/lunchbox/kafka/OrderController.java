package com.learningquiz.lunchbox.kafka;

import java.util.Map;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

/** Try it: POST /orders?customer=amara&orderId=A1&item=pad-thai&quantity=1 then GET /kitchen */
@RestController
public class OrderController {

    private final Till till;
    private final Kitchen kitchen;

    public OrderController(Till till, Kitchen kitchen) {
        this.till = till;
        this.kitchen = kitchen;
    }

    @PostMapping("/orders")
    public String order(@RequestParam String customer, @RequestParam String orderId,
                        @RequestParam String item, @RequestParam int quantity) throws Exception {
        var result = till.send(customer, orderId, item, quantity);
        return "sent to partition " + result.getRecordMetadata().partition();
    }

    @GetMapping("/kitchen")
    public Map<String, Object> kitchen() {
        return Map.of("cooked", kitchen.cooked(), "deadLetters", kitchen.deadLetters());
    }
}
