using emp_mgmt_dotnet.Repository;
using Microsoft.AspNetCore.Mvc;

namespace emp_mgmt_dotnet.Controllers;

[ApiController]
[Route("[controller]")]
public class EmployeeController : ControllerBase
{

    private readonly EmployeeRepository _employeeRepository;
    private readonly ILogger<EmployeeController> _logger;

    public EmployeeController(ILogger<EmployeeController> logger, EmployeeRepository employeeRepository)
    {
        _logger = logger;
        _employeeRepository = employeeRepository;
    }

    [HttpPost]
    public IActionResult AddEmployee(Employee employee)
    {
        if (_employeeRepository.AddEmployee(employee))
        {
            return CreatedAtAction(nameof(GetEmployee), new { id = employee.Id }, employee);
        }
        else
        {
            return StatusCode(500, "An error occurred while adding the employee.");
        }
    }

    [HttpGet]
    public IActionResult GetEmployees()
    {
        var employees = _employeeRepository.GetAllEmployees();
        return StatusCode(200, employees);
    }

    [HttpGet("{id:long}")]
    public IActionResult GetEmployee(long id)
    {
         var employee = _employeeRepository.GetEmployeeById(id);
        return StatusCode(200, employee);
    }

    [HttpDelete("{id:long}")]
    public IActionResult DeleteEmployee(long id)
    {
        try{
            bool deleted = _employeeRepository.DeleteEmployee(id);
            return StatusCode(200, "employee deleted succeessfully");
        }
        catch(Exception ex)
        {
            _logger.LogError(ex, "There is error while deleting employee");
            return StatusCode(500, "employee not deleted");
        }
    }
}
