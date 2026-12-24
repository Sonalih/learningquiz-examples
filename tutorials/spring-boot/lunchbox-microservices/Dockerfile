# One Dockerfile for all three services: pick one with --build-arg SERVICE=menu-service
FROM eclipse-temurin:21-jdk AS build
WORKDIR /src
COPY . .
ARG SERVICE
RUN ./gradlew --no-daemon -q :${SERVICE}:bootJar && cp ${SERVICE}/build/libs/${SERVICE}-1.0.0.jar /app.jar

FROM eclipse-temurin:21-jre
# Run as a normal user, not root
RUN useradd --system --no-create-home app
USER app
COPY --from=build /app.jar /app/app.jar
# Use up to 75% of the container's memory for the Java heap
ENTRYPOINT ["java", "-XX:MaxRAMPercentage=75", "-jar", "/app/app.jar"]
