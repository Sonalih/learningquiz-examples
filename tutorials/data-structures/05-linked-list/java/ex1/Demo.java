class Demo {
    static class Node {
        int value; Node next;
        Node(int value, Node next) { this.value = value; this.next = next; }
    }

    static String show(Node n) {
        StringBuilder sb = new StringBuilder();
        for (; n != null; n = n.next) sb.append(n.value).append(n.next != null ? " -> " : "");
        return sb.toString();
    }

    static Node reverse(Node head) {
        Node prev = null;
        while (head != null) {
            Node next = head.next;     // remember the rest
            head.next = prev;          // flip this arrow
            prev = head;               // step forward
            head = next;
        }
        return prev;
    }

    public static void main(String[] args) {
        Node head = null;
        for (int v = 3; v >= 1; v--) head = new Node(v, head);   // add at the head is O(1)
        System.out.println(show(head));
        head = reverse(head);
        System.out.println(show(head));
    }
}
