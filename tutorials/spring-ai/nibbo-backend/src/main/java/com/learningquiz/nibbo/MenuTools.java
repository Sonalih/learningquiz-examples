package com.learningquiz.nibbo;

import java.util.Map;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.ai.tool.annotation.ToolParam;

/**
 * Tools give the AI hands: plain Java methods it is allowed to call.
 * Note what is NOT here: no tool to refund money or delete orders.
 */
public class MenuTools {

    private final Map<String, Integer> pricesPence = Map.of(
            "falafel-wrap", 650, "pad-thai", 820, "jacket-potato", 540);

    @Tool(description = "Get the price of one dish, in pence")
    public int priceOf(@ToolParam(description = "dish name, like falafel-wrap") String dish) {
        Integer price = pricesPence.get(dish);
        if (price == null) {
            throw new IllegalArgumentException("No dish called " + dish);
        }
        return price;
    }

    @Tool(description = "Is this dish available today?")
    public boolean isAvailable(@ToolParam(description = "dish name") String dish) {
        return pricesPence.containsKey(dish) && !dish.equals("jacket-potato");
    }
}
