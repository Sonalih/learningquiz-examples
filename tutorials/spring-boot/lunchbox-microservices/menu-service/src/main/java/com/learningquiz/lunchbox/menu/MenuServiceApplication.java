package com.learningquiz.lunchbox.menu;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

/** Menu service: knows every dish, its price and whether the kitchen has it today. */
@SpringBootApplication
public class MenuServiceApplication {
    public static void main(String[] args) {
        SpringApplication.run(MenuServiceApplication.class, args);
    }
}
