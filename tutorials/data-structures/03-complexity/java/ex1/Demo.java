class Demo {
    public static void main(String[] args) {
        for (int n : new int[]{10, 100, 1000}) {
            long linear = 0, quadratic = 0, halvings = 0;
            for (int i = 0; i < n; i++) linear++;                              // one pass
            for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) quadratic++; // a loop inside a loop
            for (int x = n; x > 1; x /= 2) halvings++;                         // halve the problem each time
            System.out.println("n=" + n + "  halving=" + halvings + "  one loop=" + linear + "  nested loops=" + quadratic);
        }
    }
}
