public class Demo {
    public static void main(String[] args) {
        int quantity = 3;
        double price = 19.99;
        String customer = "Ada";
        boolean paid = false;
        var total = quantity * price;                       // var: the compiler infers double
        System.out.println(customer + " owes " + total + ", paid: " + paid);

        long biggest = Integer.MAX_VALUE;
        System.out.println("biggest int + 1 = " + (biggest + 1));    // wraps around, no error
        System.out.println("0.1 + 0.2 = " + (0.1 + 0.2));            // decimals are approximate
    }
}

// requires Java 17
