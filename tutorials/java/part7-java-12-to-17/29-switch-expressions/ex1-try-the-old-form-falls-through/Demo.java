public class Demo {
    enum Level { LOW, MEDIUM, HIGH }

    static String day(int d) {
        String result = "";
        switch (d) {
            case 1:
            case 7:
                result += "Weekend ";
            case 2:
                result += "Monday-ish ";
                break;
            default:
                result += "Other ";
        }
        return result.trim();
    }

    static int stars(Level level) {
        return switch (level) {                  // every constant is listed, so no default is needed
            case LOW -> 1;
            case MEDIUM -> 2;
            case HIGH -> {
                int bonus = 1;
                yield 2 + bonus;
            }
        };
    }

    public static void main(String[] args) {
        System.out.println(day(1) + ", " + day(4) + ", " + day(9));
        for (Level level : Level.values()) {
            System.out.println(level + " -> " + stars(level));
        }
        String text = switch (args.length) {
            case 0 -> "no arguments";
            case 1 -> "one argument";
            default -> "many arguments";
        };
        System.out.println(text);
    }
}

// requires Java 14
