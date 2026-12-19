# Pre requisite for vs code 

extension - .NET Install Tool, there is c# doctor. check .net version required for that dev kit to work. Once that is working you can see .net project like Visual studio

# Generate the dotnet core web api project

```powershell
dotnet new webapi --use-controllers -o emp_mgmt_dotnet
```

# build project

```powershell
dotnet build .\emp_mgmt_dotnet.csproj
```

# run project 

```powershell
dotnet run
dotnet run -p:EnableProjectDataOnBuild=false
```

# add nuget packages

```powershell
dotnet add package Microsoft.EntityFrameworkCore.Sqlite --version "10.0.*"
dotnet add package Microsoft.EntityFrameworkCore.Design --version "10.0.*"
 ```

# Apply migration for database changes (time being we can have on model creating)

```bash
dotnet ef migrations add InitialCreate
dotnet ef database update
```


# Swagger page
note : Swashbuckle.AspNetCore nuget reference will add swagger package but need to add to middleware in program.cs

```c#
    app.UseSwagger();
    app.UseSwaggerUI();
```

http://localhost:5227/swagger/index.html

# Build docker image

```powershell
docker build -t emp_mgmt_dotnet -f Dockerfile .
docker run --rm -p 8080:8080 -e ASPNETCORE_ENVIRONMENT=Development emp_mgmt_dotnet
```

# Run docker container

```powershell
docker run --rm -p 8080:8080 -e ASPNETCORE_ENVIRONMENT=Development emp_mgmt_dotnet
```
Note: ASPNETCORE_ENVIRONMENT=Development we given since program we mentioned to enable for dev enviornment only

Open Swagger at http://localhost:8080/swagger/index.html. The `-p 8080:8080` option publishes the container's HTTP port on your machine, and Development enables Swagger in this app.

<img width="1491" height="847" alt="image" src="https://github.com/user-attachments/assets/b07a6b76-c00d-4d74-82c7-2bb13f47379f" />
