class Demo {
    static class Node {
        int key; Node left, right;
        Node(int key) { this.key = key; }
    }

    static Node insert(Node root, int key) {
        if (root == null) return new Node(key);
        if (key < root.key) root.left = insert(root.left, key);        // smaller keys go left
        else if (key > root.key) root.right = insert(root.right, key); // larger keys go right
        return root;
    }

    static int height(Node n) { return n == null ? 0 : 1 + Math.max(height(n.left), height(n.right)); }

    static boolean contains(Node n, int key) {
        while (n != null && n.key != key) n = key < n.key ? n.left : n.right;
        return n != null;
    }

    public static void main(String[] args) {
        Node chain = null, balanced = null;
        for (int k = 1; k <= 7; k++) chain = insert(chain, k);                            // sorted input
        for (int k : new int[]{4, 2, 6, 1, 3, 5, 7}) balanced = insert(balanced, k);      // same keys, better order
        System.out.println("height sorted order: " + height(chain) + ", mixed order: " + height(balanced));
        System.out.println("contains 5: " + contains(balanced, 5) + ", contains 9: " + contains(balanced, 9));
    }
}
