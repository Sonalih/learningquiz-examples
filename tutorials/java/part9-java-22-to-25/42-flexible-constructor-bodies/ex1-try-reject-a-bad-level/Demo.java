public class Demo {
    static class Person {
        final String name;

        Person(String name) {
            this.name = name;
            System.out.println("Person created for " + name);
            describe();                                    // the superclass calls an overridable method
        }

        void describe() { System.out.println("a person"); }
    }

    static class Employee extends Person {
        private final int level;

        Employee(String name, int level) {
            if (level < 1) {                               // prologue: runs before super(...)
                throw new IllegalArgumentException("level must be at least 1");
            }
            String clean = name.strip();                   // prepare the argument
            this.level = level;                            // assign a field before super(...)
            super(clean);
        }

        @Override
        void describe() { System.out.println("an employee of level " + level); }
    }

    public static void main(String[] args) {
        new Employee("  Ada ", 3);
        new Employee("Bob", 0);
    }
}

// requires Java 25
// expect-error: this version stops with an error on purpose, so you can see the message.
