using System;
namespace emp_mgmt_dotnet.Repository;

public class EmployeeRepository
{
    private readonly EmployeeDbContext _context;

    public EmployeeRepository(EmployeeDbContext context)
    {
        _context = context;
    }

    public bool AddEmployee(Employee employee)
    {
        try
        {
            _context.Employees.Add(employee);
            _context.SaveChanges();
            return true;
        }
        catch (Exception ex)
        {
            // Log the exception or handle it as needed
            Console.WriteLine($"Error adding employee: {ex.Message}");
            return false;
        }
    }

    public IEnumerable<Employee> GetAllEmployees()
    {
        return _context.Employees.ToList();
    }

    public Employee? GetEmployeeById(long id)
    {
        return _context.Employees.Find(id);
    }

    public bool UpdateEmployee(Employee employee)
    {
        try
        {
            _context.Employees.Update(employee);
            _context.SaveChanges();
            return true;
        }
        catch (Exception ex)
        {
            // Log the exception or handle it as needed
            Console.WriteLine($"Error updating employee: {ex.Message}");
            return false;
        }
    }

    public bool DeleteEmployee(long id)
    {
        try
        {
            var employee = _context.Employees.Find(id);
            if (employee == null)
            {
                return false; // Employee not found
            }

            _context.Employees.Remove(employee);
            _context.SaveChanges();
            return true;
        }
        catch (Exception ex)
        {
            // Log the exception or handle it as needed
            Console.WriteLine($"Error deleting employee: {ex.Message}");
            return false;
        }
    }
}
