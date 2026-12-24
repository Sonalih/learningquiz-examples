package com.learningquiz.lunchbox.order;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.Id;
import jakarta.persistence.Table;

/** A saved order. The table is "lunch_orders" because ORDER is a reserved word in SQL. */
@Entity
@Table(name = "lunch_orders")
public class LunchOrder {

    @Id
    @GeneratedValue
    private Long id;
    private String item;
    private int quantity;
    private int totalPence;
    private String rider;
    private int etaMinutes;

    protected LunchOrder() {
    }

    public LunchOrder(String item, int quantity, int totalPence) {
        this.item = item;
        this.quantity = quantity;
        this.totalPence = totalPence;
    }

    public Long getId() { return id; }
    public String getItem() { return item; }
    public int getQuantity() { return quantity; }
    public int getTotalPence() { return totalPence; }
    public String getRider() { return rider; }
    public int getEtaMinutes() { return etaMinutes; }

    public void assignRider(String rider, int etaMinutes) {
        this.rider = rider;
        this.etaMinutes = etaMinutes;
    }
}
