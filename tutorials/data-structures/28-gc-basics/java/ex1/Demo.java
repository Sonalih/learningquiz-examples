import java.util.*;

class Demo {
    static class Obj {
        final String name; final List<Obj> refs = new ArrayList<>(); boolean marked;
        Obj(String name) { this.name = name; }
    }

    static void mark(Obj o) {                       // follow references from a root
        if (o.marked) return;                       // already visited (this also stops cycles)
        o.marked = true;
        for (Obj r : o.refs) mark(r);
    }

    public static void main(String[] args) {
        Obj a = new Obj("A"), b = new Obj("B"), c = new Obj("C"), d = new Obj("D"), e = new Obj("E");
        a.refs.add(b); b.refs.add(c);               // A -> B -> C, reachable from the root
        d.refs.add(e); e.refs.add(d);               // D <-> E point at each other, but no root reaches them
        List<Obj> heap = List.of(a, b, c, d, e);
        mark(a);                                    // 1. MARK from the root set {A}
        List<String> kept = new ArrayList<>(), swept = new ArrayList<>();
        for (Obj o : heap) {                        // 2. SWEEP the whole heap
            if (o.marked) { kept.add(o.name); o.marked = false; } else swept.add(o.name);
        }
        System.out.println("kept:  " + kept);
        System.out.println("swept: " + swept + "  (a cycle is still garbage)");
    }
}
