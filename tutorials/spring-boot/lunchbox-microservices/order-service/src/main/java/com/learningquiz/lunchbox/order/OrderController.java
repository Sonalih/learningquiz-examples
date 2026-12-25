package com.learningquiz.lunchbox.order;

import java.util.List;
import java.util.Optional;

import org.springframework.beans.factory.ObjectProvider;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.client.HttpServerErrorException;
import org.springframework.web.client.ResourceAccessException;

@RestController
public class OrderController {

    public record OrderRequest(String item, int quantity) {
    }

    public record OrderReply(Long orderId, String status, String message, int totalPence, String rider, int etaMinutes) {
        static OrderReply problem(String status, String message) {
            return new OrderReply(null, status, message, 0, null, 0);
        }
    }

    private final MenuClient menu;
    private final DeliveryClient delivery;
    private final LunchOrderRepository orders;
    private final ObjectProvider<OrderEvents> events;

    public OrderController(MenuClient menu, DeliveryClient delivery, LunchOrderRepository orders,
                           ObjectProvider<OrderEvents> events) {
        this.menu = menu;
        this.delivery = delivery;
        this.orders = orders;
        this.events = events;
    }

    @PostMapping("/orders")
    public ResponseEntity<OrderReply> place(@RequestBody OrderRequest request) {
        Optional<MenuClient.MenuItem> dish;
        try {
            dish = menu.find(request.item());
        } catch (ResourceAccessException | HttpServerErrorException e) {
            // All retries failed: say so clearly and fast, instead of hanging the customer's app
            return ResponseEntity.status(HttpStatus.SERVICE_UNAVAILABLE).body(OrderReply.problem(
                    "TRY_AGAIN", "The menu is busy right now. Please try again in a minute."));
        }
        if (dish.isEmpty()) {
            return ResponseEntity.status(HttpStatus.NOT_FOUND)
                    .body(OrderReply.problem("NOT_ON_MENU", request.item() + " is not on the menu."));
        }
        if (!dish.get().available()) {
            return ResponseEntity.status(HttpStatus.CONFLICT)
                    .body(OrderReply.problem("SOLD_OUT", request.item() + " is sold out today."));
        }
        LunchOrder order = orders.save(
                new LunchOrder(request.item(), request.quantity(), dish.get().pricePence() * request.quantity()));
        DeliveryClient.Delivery booked = delivery.book(order.getId(), order.getItem());
        order.assignRider(booked.rider(), booked.etaMinutes());
        orders.save(order);
        events.ifAvailable(e -> e.orderPlaced(order));  // on AWS: tell the queue
        return ResponseEntity.status(HttpStatus.CREATED).body(new OrderReply(order.getId(), "CONFIRMED",
                "Order placed.", order.getTotalPence(), order.getRider(), order.getEtaMinutes()));
    }

    @GetMapping("/orders")
    public List<LunchOrder> all() {
        return orders.findAll();
    }
}
