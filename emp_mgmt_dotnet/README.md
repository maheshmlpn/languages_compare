# Pre requisite for vs code 

extension - .NET Install Tool, there is c# doctor. check .net version required for that dev kit to work. Once that is working you can see .net project like Visual studio

# Generate the dotnet core web api project

```powershell
dotnet new webapi --use-controllers -o emp_mgmt_dotnet
```

# run project 

```powershell
dotnet run
dotnet run -p:EnableProjectDataOnBuild=false
```

# Swagger page
note : Swashbuckle.AspNetCore nuget reference will add swagger package but need to add to middleware in program.cs

```c#
    app.UseSwagger();
    app.UseSwaggerUI();
```

http://localhost:5227/swagger/index.html