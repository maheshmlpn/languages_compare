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