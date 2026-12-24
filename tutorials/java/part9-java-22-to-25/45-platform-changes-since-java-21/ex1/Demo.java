import java.lang.classfile.ClassFile;
import java.lang.classfile.ClassModel;

public class Demo {
    public static void main(String[] args) throws Exception {
        byte[] bytes = Demo.class.getResourceAsStream("Demo.class").readAllBytes();
        ClassModel model = ClassFile.of().parse(bytes);       // the Class-File API (final in Java 24)
        System.out.println("class " + model.thisClass().asInternalName() + " has " + model.methods().size() + " methods:");
        model.methods().forEach(m -> System.out.println("  " + m.methodName().stringValue() + m.methodType().stringValue()));
    }
}

// requires Java 25
