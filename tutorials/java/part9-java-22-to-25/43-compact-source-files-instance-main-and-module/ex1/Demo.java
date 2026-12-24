void main() {
    String name = "Ada";
    List<String> words = List.of("Hello", name);        // java.base is imported automatically
    IO.println(String.join(", ", words));
    IO.println(shout(name));

    Map<String, Integer> counts = new TreeMap<>();
    for (String w : "to be or not to be".split(" ")) {
        counts.merge(w, 1, Integer::sum);
    }
    IO.println(counts);
}

String shout(String text) {
    return text.toUpperCase() + "!";
}

// requires Java 25
