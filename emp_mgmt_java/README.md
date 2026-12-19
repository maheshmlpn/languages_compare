# Getting started

We will try to create spring boot web api in vs code as one single IDE for python/java/dotnet

# VS code settings

Extensions required  - Note with extension pack others should be installed automatically
1) Extension Pack for Java
2) Maven for Java
3) Spring Boot Extension Pack
4) Project Manager for Java

# Create project in vs code
1) ctrl + shift + p

2) open spring.initializr.maven-project

3) enter group id and artifact id

4) Once loaded automatically your left menu should show loaded with "Java Projects"

5) We will be using lombok as standard dependency injection
<img width="1166" height="907" alt="image" src="https://github.com/user-attachments/assets/660e5e46-1a36-4ed6-ac1f-0ddc8dd00749" />

6) For JPA with SQLite, include `spring-boot-starter-data-jpa`,
   `hibernate-community-dialects`, and the Xerial `sqlite-jdbc` driver.
   The configured community dialect is
   `org.hibernate.community.dialect.SQLiteDialect`.


# Swagger API page
1) Since we added springdoc-openapi-starter-webmvc-ui automatically rest apis will be shown on path http://localhost:8080/swagger-ui/index.html

# Build docker image

```powershell
docker build -t emp_mgmt_java -f Dockerfile .
```

# Run docker container

## Run in terminal

```powershell
docker run --rm -p 8080:8080 emp_mgmt_java
```
## Run in background / detached mode

```powershell
docker run --rm -d 8080:8080 emp_mgmt_java
```

<img width="1833" height="946" alt="image" src="https://github.com/user-attachments/assets/7e3fd3e3-b7a1-4b48-a751-7eebcbb26273" />
