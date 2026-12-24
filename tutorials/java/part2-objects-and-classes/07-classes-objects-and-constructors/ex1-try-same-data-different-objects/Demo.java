public class Demo {
    static class Book {
        String title;
        int pages;
        static int created = 0;

        Book(String title, int pages) {
            this.title = title;
            this.pages = pages;
            created++;
        }

        Book(String title) { this(title, 100); }

        String describe() { return title + " (" + pages + " pages)"; }
    }

    public static void main(String[] args) {
        Book a = new Book("Moonlight", 612);
        Book b = new Book("Poems");
        System.out.println(a.describe());
        System.out.println(b.describe());
        System.out.println("books created: " + Book.created);
        Book twin = new Book("Moonlight", 612);
        System.out.println(a == twin);
        System.out.println(a.equals(twin));
    }
}

// requires Java 17
