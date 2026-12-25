class Demo {
    static class Node {
        final String val;
        Node prev, next;
        Node(String val) { this.val = val; }
    }

    static class DList {
        final Node head = new Node("<head>"), tail = new Node("<tail>");   // sentinels: no null checks at the ends
        int size;
        DList() { head.next = tail; tail.prev = head; }

        Node insertBefore(Node at, String v) {                  // four pointer changes, whatever the list length
            Node n = new Node(v);
            n.prev = at.prev; n.next = at;
            at.prev.next = n; at.prev = n;
            size++;
            return n;
        }
        Node addFirst(String v) { return insertBefore(head.next, v); }
        Node addLast(String v) { return insertBefore(tail, v); }
        void remove(Node n) {                                   // O(1) when you already hold the node
            n.prev.next = n.next; n.next.prev = n.prev;
            size--;
        }
        String forward() {
            StringBuilder sb = new StringBuilder();
            for (Node n = head.next; n != tail; n = n.next) sb.append(n.val).append(' ');
            return sb.toString().trim();
        }
        String backward() {
            StringBuilder sb = new StringBuilder();
            for (Node n = tail.prev; n != head; n = n.prev) sb.append(n.val).append(' ');
            return sb.toString().trim();
        }
    }

    public static void main(String[] args) {
        DList list = new DList();
        list.addLast("A"); Node b = list.addLast("B"); Node c = list.addLast("C");
        list.addFirst("Z");
        System.out.println("forward:  " + list.forward() + "   (size " + list.size + ")");
        System.out.println("backward: " + list.backward());
        list.remove(b);                                         // no search needed: b knows its neighbours
        System.out.println("after removing B: " + list.forward());
        list.remove(c); list.addFirst("C");                     // "move to front", the heart of an LRU cache
        System.out.println("C moved to front:  " + list.forward());
    }
}
