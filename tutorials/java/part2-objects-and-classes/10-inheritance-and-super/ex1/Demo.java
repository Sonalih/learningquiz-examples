public class Demo {
    public static void main(String[] args) {
        Vehicle v = new Car("Mini", 4);
        System.out.println(v.describe());
        System.out.println(new Vehicle("Cart").describe());
        System.out.println(v instanceof Car);
    }
}

class Vehicle {
    protected final String name;

    Vehicle(String name) {
        this.name = name;
        System.out.println("Vehicle constructor: " + name);
    }

    String describe() { return name + " moves"; }
}

class Car extends Vehicle {
    private final int doors;

    Car(String name, int doors) {
        super(name);
        this.doors = doors;
        System.out.println("Car constructor: " + doors + " doors");
    }

    @Override
    String describe() { return super.describe() + " on " + doors + " doors"; }
}

// requires Java 17
