import java.lang.reflect.Field;

public class Demo {
    private int secret = 7;

    public static void main(String[] args) throws Exception {
        Field value = String.class.getField("CASE_INSENSITIVE_ORDER");     // a private field inside the JDK
        try {
            value.setAccessible(true);
            System.out.println("setAccessible worked");
        } catch (RuntimeException e) {
            String msg = e.getMessage();
            System.out.println(e.getClass().getSimpleName() + ": " + msg.substring(0, msg.lastIndexOf(" to ")));
        }

        Field mine = Demo.class.getDeclaredField("secret");       // your own classes are never blocked
        mine.setAccessible(true);
        System.out.println("own field: " + mine.get(new Demo()));
    }
}

// requires Java 17
