package com.learningquiz.lunchbox.kafka;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.kafka.test.context.EmbeddedKafka;

/** Runs the whole app against a real Kafka broker that the test starts in memory. */
@SpringBootTest(properties = "spring.kafka.bootstrap-servers=${spring.embedded.kafka.brokers}")
@EmbeddedKafka(partitions = 3)
class LunchboxOrdersTest {

    @Autowired
    Till till;

    @Autowired
    Kitchen kitchen;

    @Test
    void everyOrderIsCookedOrParkedNoneVanish() throws Exception {
        System.out.println();
        System.out.println("=== 7 orders from 3 customers, one of them broken");
        Map<String, Integer> partitionOf = new HashMap<>();
        String[][] orders = {
                {"amara", "A1", "pad-thai", "1"}, {"leo", "L1", "falafel-wrap", "2"},
                {"amara", "A2", "falafel-wrap", "1"}, {"priya", "P1", "mystery-meal", "1"},
                {"leo", "L2", "pad-thai", "1"}, {"amara", "A3", "jacket-potato", "1"},
                {"priya", "P2", "pad-thai", "3"}};
        for (String[] o : orders) {
            int partition = till.send(o[0], o[1], o[2], Integer.parseInt(o[3])).getRecordMetadata().partition();
            Integer before = partitionOf.putIfAbsent(o[0], partition);
            assertThat(before == null || before == partition)
                    .as("same customer, same partition").isTrue();
        }

        long deadline = System.currentTimeMillis() + 30_000;
        while ((kitchen.cooked().size() < 6 || kitchen.deadLetters().size() < 1)
                && System.currentTimeMillis() < deadline) {
            Thread.sleep(100);
        }

        System.out.println();
        System.out.println("cooked:       " + kitchen.cooked().size() + " orders");
        System.out.println("dead letters: " + kitchen.deadLetters());
        assertThat(kitchen.cooked()).hasSize(6);
        assertThat(kitchen.deadLetters()).containsExactly("P1,mystery-meal,1");

        // One customer's orders are cooked in the order they were placed
        List<String> amara = new ArrayList<>(kitchen.cooked().stream().filter(v -> v.startsWith("A")).toList());
        System.out.println("amara's orders, in cooking order: " + amara);
        assertThat(amara).containsExactly("A1,pad-thai,1", "A2,falafel-wrap,1", "A3,jacket-potato,1");
    }
}
