public class Demo {
    public static void main(String[] args) {
        String json = """
                {
                  "name": "Aisha",
                  "active": true\s
                }
                """;
        System.out.print(json);
        System.out.println("lines: " + json.lines().count() + ", length: " + json.length());

        var query = """
                SELECT id, name
                FROM users
                WHERE city = '%s'
                """.formatted("Pune");
        System.out.print(query);

        var joined = """
                one long \
                line
                """;
        System.out.print(joined);
    }
}

// requires Java 15
