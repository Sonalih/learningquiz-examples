import java.util.*;

class Demo {
    static class Node {
        int key; Node left, right;
        Node(int key, Node left, Node right) { this.key = key; this.left = left; this.right = right; }
    }

    static void inorder(Node n, List<Integer> out) {
        if (n == null) return;
        inorder(n.left, out); out.add(n.key); inorder(n.right, out);       // left, node, right
    }
    static void preorder(Node n, List<Integer> out) {
        if (n == null) return;
        out.add(n.key); preorder(n.left, out); preorder(n.right, out);     // node, left, right
    }
    static void postorder(Node n, List<Integer> out) {
        if (n == null) return;
        postorder(n.left, out); postorder(n.right, out); out.add(n.key);   // left, right, node
    }
    static List<Integer> levelOrder(Node root) {
        List<Integer> out = new ArrayList<>();
        Deque<Node> queue = new ArrayDeque<>(List.of(root));
        while (!queue.isEmpty()) {
            Node n = queue.poll(); out.add(n.key);
            if (n.left != null) queue.add(n.left);
            if (n.right != null) queue.add(n.right);
        }
        return out;
    }

    public static void main(String[] args) {
        Node tree = new Node(4, new Node(2, new Node(1, null, null), new Node(3, null, null)),
                                new Node(6, new Node(5, null, null), new Node(7, null, null)));
        List<Integer> a = new ArrayList<>(), b = new ArrayList<>(), c = new ArrayList<>();
        inorder(tree, a); preorder(tree, b); postorder(tree, c);
        System.out.println("in-order:    " + a);
        System.out.println("pre-order:   " + b);
        System.out.println("post-order:  " + c);
        System.out.println("level-order: " + levelOrder(tree));
    }
}
