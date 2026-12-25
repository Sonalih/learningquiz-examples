package com.learningquiz.nibbo;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Set;

import org.springframework.ai.document.Document;
import org.springframework.ai.embedding.Embedding;
import org.springframework.ai.embedding.EmbeddingModel;
import org.springframework.ai.embedding.EmbeddingRequest;
import org.springframework.ai.embedding.EmbeddingResponse;

/**
 * A tiny embedding model that needs no API key: each word adds 1 to one of 64 slots.
 * Texts that share words get similar vectors, which is enough for the vector store
 * to find the right handbook page. A real embedding model also understands meaning.
 */
public class WordCountEmbeddingModel implements EmbeddingModel {

    private static final int SIZE = 64;
    private static final Set<String> SKIP = Set.of("the", "and", "any", "are", "does", "what", "which", "for", "from");

    @Override
    public EmbeddingResponse call(EmbeddingRequest request) {
        List<Embedding> embeddings = new ArrayList<>();
        List<String> texts = request.getInstructions();
        for (int i = 0; i < texts.size(); i++) {
            embeddings.add(new Embedding(vector(texts.get(i)), i));
        }
        return new EmbeddingResponse(embeddings);
    }

    @Override
    public float[] embed(Document document) {
        return vector(document.getText());
    }

    static float[] vector(String text) {
        float[] v = new float[SIZE];
        for (String word : text.toLowerCase(Locale.ROOT).split("[^a-z0-9]+")) {
            if (word.length() > 2 && !SKIP.contains(word)) {
                v[Math.floorMod(word.hashCode(), SIZE)] += 1;
            }
        }
        return v;
    }
}
