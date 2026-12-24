package com.learningquiz.lunchbox.menu;

/** One dish. Prices are in pence so we never round money with doubles. */
public record MenuItem(String name, int pricePence, boolean available) {
}
