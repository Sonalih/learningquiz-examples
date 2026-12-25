package com.learningquiz.nibbo;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class NibboController {

    public record Question(String text) {
    }

    public record Answer(String text) {
    }

    private final ChatClient chat;
    private final ChatClient handbook;

    public NibboController(@Qualifier("chatClient") ChatClient chat,
                           @Qualifier("handbookClient") ChatClient handbook) {
        this.chat = chat;
        this.handbook = handbook;
    }

    /** Questions about Lunchbox rules, answered from the handbook (RAG). */
    @PostMapping("/ask")
    public Answer ask(@RequestBody Question question) {
        return new Answer(handbook.prompt().user(question.text()).call().content());
    }

    /** A customer's message in their own words, turned into a typed order (structured output). */
    @PostMapping("/orders/from-text")
    public LunchOrder orderFromText(@RequestBody Question message) {
        return chat.prompt()
                .user("Turn this into a lunch order. Customer said: " + message.text())
                .call()
                .entity(LunchOrder.class);
    }

    /** Free chat, behind the safety guard. */
    @PostMapping("/chat")
    public Answer chat(@RequestBody Question message) {
        return new Answer(chat.prompt().user(message.text()).call().content());
    }
}
