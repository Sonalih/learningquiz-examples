import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.function.Predicate;

public class Demo {
    public static void main(String[] args) throws IOException {
        System.out.println("blank? " + "   ".isBlank() + ", empty? " + "   ".isEmpty());

        String padded = "  tea  ";             // two EM SPACE characters around the word
        System.out.println("trim " + padded.trim().length() + " characters, strip " + padded.strip().length());
        System.out.println("-".repeat(-1));

        Path file = Files.createTempFile("notes", ".txt");
        Files.writeString(file, "first line\n   \nlast line\n");
        String content = Files.readString(file);
        long withText = content.lines().filter(Predicate.not(String::isBlank)).count();
        System.out.println("lines: " + content.lines().count() + ", with text: " + withText);
        Files.delete(file);

        String[] words = List.of("fix", "the", "bug").toArray(String[]::new);
        System.out.println(words.length + " words, first is " + words[0]);
    }
}

// requires Java 11
// expect-error: this version stops with an error on purpose, so you can see the message.
