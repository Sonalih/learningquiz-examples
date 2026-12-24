package com.learningquiz.nibbo;

/** Structured output: Spring AI turns the model's JSON answer into this record. */
public record LunchOrder(String item, int quantity, String notes) {
}
