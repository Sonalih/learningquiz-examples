import java.time.*;
import java.time.format.DateTimeFormatter;
import java.util.Locale;

public class Demo {
    public static void main(String[] args) {
        LocalDate start = LocalDate.of(2025, 3, 31);
        System.out.println(start.plusMonths(1));
        System.out.println(Period.between(LocalDate.of(1990, 5, 20), start));
        System.out.println(Duration.between(LocalTime.of(9, 0), LocalTime.of(17, 30)));

        ZonedDateTime paris = ZonedDateTime.of(LocalDateTime.of(2025, 6, 1, 9, 0), ZoneId.of("Europe/Paris"));
        ZonedDateTime tokyo = paris.withZoneSameInstant(ZoneId.of("Asia/Tokyo"));
        System.out.println(paris + " -> " + tokyo.toLocalDateTime());

        Instant moment = Instant.parse("2025-06-01T07:00:00Z");
        System.out.println(moment.equals(paris.toInstant()) + " " + moment.plusSeconds(3600));
        System.out.println(DateTimeFormatter.ofPattern("dd MMM yyyy", Locale.ENGLISH).format(start));
        System.out.println(start.getDayOfWeek());
    }
}

// requires Java 17
