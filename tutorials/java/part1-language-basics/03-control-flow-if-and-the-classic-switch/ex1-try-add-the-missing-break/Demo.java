public class Demo {
    static String grade(int score) {
        if (score >= 90) return "A";
        else if (score >= 75) return "B";
        else if (score >= 50) return "C";
        return "F";
    }

    public static void main(String[] args) {
        System.out.println(grade(95) + " " + grade(80) + " " + grade(50) + " " + grade(10));

        int day = 6;
        switch (day) {
            case 6:
            case 7:
                System.out.println("weekend");
                break;
            default:
                System.out.println("weekday");
        }

        int level = 1;
        switch (level) {
            case 1:
                System.out.println("low");
                break;
            case 2:
                System.out.println("mid");
                break;
            default:
                System.out.println("high");
        }
    }
}

// requires Java 17
