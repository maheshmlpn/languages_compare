using Microsoft.AspNetCore.Mvc;

namespace emp_mgmt_dotnet.Controllers;

[ApiController]
[Route("[controller]")]
public class EmployeeController : ControllerBase
{

    private readonly ILogger<EmployeeController> _logger;

    public EmployeeController(ILogger<EmployeeController> logger)
    {
        _logger = logger;
    }

    [HttpGet(Name = "GetEmployee")]
    public IEnumerable<Employee> Get()
    {
        return Enumerable.Range(1, 5).Select(index => new Employee
        {
            Id = index,
            FirstName = "Mahesh",
            LastName = "Kumar",
            Email = "mahesh.kumar@example.com",
            PhoneNumber = "123-456-7890",
            HireDate = DateTime.Now.AddDays(index),
            JobTitle = "Software Engineer",
            Salary = Random.Shared.Next(50000, 100000) 
        })
        .ToArray();
    }
}
