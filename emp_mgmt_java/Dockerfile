# Stage 1: Build using pre-installed Maven + JDK 21
FROM maven:3.9-eclipse-temurin-21 AS build
WORKDIR /app

# Copy only pom.xml first to cache dependencies
COPY pom.xml ./
RUN mvn dependency:go-offline

# Copy source code and build the JAR
COPY src ./src
RUN mvn clean package -DskipTests
# make directory for our sql lite database as it is stored in ./data outside our code
RUN mkdir -p /app/data

# Stage 2: Distroless Runtime
FROM gcr.io/distroless/java21-debian13:nonroot
WORKDIR /app
COPY --from=build /app/target/*.jar emp_mgmt_java.jar

COPY --from=build --chown=65532:65532 /app/data /app/data
#  /app/data either doesn't exist inside the container or is owned by root—and our Distroless nonroot user (65532) doesn't have permission to create folders or write files there.
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "/app/emp_mgmt_java.jar"]