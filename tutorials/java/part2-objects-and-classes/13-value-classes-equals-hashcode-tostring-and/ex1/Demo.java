import java.util.*;

public class Demo {
    public static void main(String[] args) {
        Set<Money> set = new HashSet<>();
        set.add(new Money(5, "EUR"));
        set.add(new Money(5, "EUR"));
        System.out.println("set size " + set.size() + " -> " + set);

        Pt p = new Pt(1);
        Set<Pt> pts = new HashSet<>();
        pts.add(p);
        p.id = 2;
        System.out.println("contains after the change: " + pts.contains(p) + ", size " + pts.size());
    }
}

final class Money {
    private final int amount;
    private final String currency;

    Money(int amount, String currency) { this.amount = amount; this.currency = currency; }

    @Override public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof Money)) return false;
        Money m = (Money) o;
        return amount == m.amount && currency.equals(m.currency);
    }

    @Override public int hashCode() { return Objects.hash(amount, currency); }

    @Override public String toString() { return amount + " " + currency; }
}

class Pt {
    int id;
    Pt(int id) { this.id = id; }
    @Override public boolean equals(Object o) { return o instanceof Pt && ((Pt) o).id == id; }
    @Override public int hashCode() { return Objects.hash(id); }
}

// requires Java 17
