public class Demo {
    public static void main(String[] args) {
        Animal[] zoo = {new Dog(), new Cat(), new Animal()};
        for (Animal a : zoo) System.out.println(a.speak());

        Printer p = new Printer();
        Object o = "text";
        p.show("text");
        p.show(42);
        p.show((String) o);
    }
}

class Animal { String speak() { return "..."; } }
class Dog extends Animal { @Override String speak() { return "Woof"; } }
class Cat extends Animal { @Override String speak() { return "Meow"; } }

class Printer {
    void show(String s) { System.out.println("String: " + s); }
    void show(int n) { System.out.println("int: " + n); }
    void show(Object o) { System.out.println("Object: " + o); }
}

// requires Java 17
