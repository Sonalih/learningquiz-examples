package com.learningquiz.nibbo;

import java.util.List;
import java.util.Locale;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.stream.Collectors;

import org.springframework.ai.chat.messages.AssistantMessage;
import org.springframework.ai.chat.messages.Message;
import org.springframework.ai.chat.model.ChatModel;
import org.springframework.ai.chat.model.ChatResponse;
import org.springframework.ai.chat.model.Generation;
import org.springframework.ai.chat.prompt.Prompt;

/**
 * A small stand-in for a real AI model, so every example runs with no API key and no cost.
 * It follows simple rules instead of thinking, but Spring AI talks to it exactly as it
 * would talk to OpenAI, Anthropic or Ollama: through the ChatModel interface.
 * To use a real model, add its Spring AI starter and remove the ChatModel bean in AiConfig.
 */
public class OfflineChatModel implements ChatModel {

    private static final Pattern QUANTITY = Pattern.compile("\\b(\\d+|one|two|three|four)\\b");

    @Override
    public ChatResponse call(Prompt prompt) {
        String all = prompt.getInstructions().stream().map(Message::getText)
                .collect(Collectors.joining("\n"));
        return new ChatResponse(List.of(new Generation(new AssistantMessage(answer(all)))));
    }

    private String answer(String prompt) {
        // 1. Asked for JSON (structured output): pull the order out of the customer's words
        if (prompt.contains("JSON")) {
            return orderAsJson(prompt);
        }
        // 2. Handbook text was added to the prompt (RAG): answer only from it
        List<String> facts = prompt.lines().map(String::strip)
                .filter(line -> line.startsWith("[handbook]")).toList();
        if (!facts.isEmpty()) {
            return "From the Lunchbox handbook: " + facts.get(0).substring("[handbook]".length()).strip();
        }
        // 3. Nothing to go on: say so, instead of making something up
        return "I don't know. That isn't in the Lunchbox handbook, so I won't guess.";
    }

    private String orderAsJson(String prompt) {
        String request = prompt.toLowerCase(Locale.ROOT);
        int marker = request.indexOf("customer said:");
        if (marker >= 0) {
            request = request.substring(marker);
        }
        String item = request.contains("falafel") ? "falafel-wrap"
                : request.contains("thai") ? "pad-thai"
                : request.contains("potato") ? "jacket-potato" : "unknown";
        int quantity = 1;
        Matcher m = QUANTITY.matcher(request);
        if (m.find()) {
            quantity = switch (m.group(1)) {
                case "one" -> 1;
                case "two" -> 2;
                case "three" -> 3;
                case "four" -> 4;
                default -> Integer.parseInt(m.group(1));
            };
        }
        String notes = request.contains("no onion") ? "no onions" : "";
        return "{\"item\":\"" + item + "\",\"quantity\":" + quantity + ",\"notes\":\"" + notes + "\"}";
    }
}
