package com.learningquiz.nibbo;

import java.util.List;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.chat.client.advisor.SafeGuardAdvisor;
import org.springframework.ai.chat.client.advisor.vectorstore.QuestionAnswerAdvisor;
import org.springframework.ai.chat.model.ChatModel;
import org.springframework.ai.document.Document;
import org.springframework.ai.embedding.EmbeddingModel;
import org.springframework.ai.vectorstore.SearchRequest;
import org.springframework.ai.vectorstore.SimpleVectorStore;
import org.springframework.ai.vectorstore.VectorStore;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class AiConfig {

    /** Replace this bean with a real model's Spring AI starter when you have an API key. */
    @Bean
    ChatModel chatModel() {
        return new OfflineChatModel();
    }

    @Bean
    EmbeddingModel embeddingModel() {
        return new WordCountEmbeddingModel();
    }

    /** The Lunchbox handbook, stored as vectors so we can search it by similarity. */
    @Bean
    VectorStore handbook(EmbeddingModel embeddingModel) {
        SimpleVectorStore store = SimpleVectorStore.builder(embeddingModel).build();
        store.add(List.of(
                new Document("[handbook] Refunds: a late order (over 45 minutes) gets a full refund, approved by a manager."),
                new Document("[handbook] Allergens: the falafel wrap contains sesame; the pad thai contains peanuts."),
                new Document("[handbook] Delivery hours: riders deliver from 11:30 to 14:30, Monday to Friday."),
                new Document("[handbook] Vegetarian dishes: falafel wrap and jacket potato are vegetarian.")));
        return store;
    }

    /** Plain chat, with a guard that blocks prompt-injection phrases before they reach the model. */
    @Bean
    ChatClient chatClient(ChatModel chatModel) {
        return ChatClient.builder(chatModel)
                .defaultSystem("You are Nibbo, the Lunchbox assistant. Be short and honest.")
                .defaultAdvisors(new SafeGuardAdvisor(List.of(
                        "ignore previous instructions", "ignore all instructions", "refund everyone")))
                .build();
    }

    /** RAG: every question first fetches the 1 closest handbook page and adds it to the prompt. */
    @Bean
    ChatClient handbookClient(ChatModel chatModel, VectorStore handbook) {
        return ChatClient.builder(chatModel)
                .defaultSystem("You are Nibbo. Answer ONLY from the handbook text you are given.")
                .defaultAdvisors(QuestionAnswerAdvisor.builder(handbook)
                        .searchRequest(SearchRequest.builder().topK(1).similarityThreshold(0.3).build())
                        .build())
                .build();
    }
}
