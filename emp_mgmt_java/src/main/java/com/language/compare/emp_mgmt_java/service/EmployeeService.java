package com.language.compare.emp_mgmt_java.service;

import org.springframework.stereotype.Service;
import java.util.List;
import com.language.compare.emp_mgmt_java.model.Employee;
import com.language.compare.emp_mgmt_java.repository.EmployeeRepository;

@Service
public class EmployeeService {

    EmployeeRepository employeeRepository;

    public EmployeeService(EmployeeRepository employeeRepository) {
        this.employeeRepository = employeeRepository;
    }

    public List<Employee> getAllEmployees() {
        // Logic to retrieve all employees from the database
        return employeeRepository.findAll();
    }  

    public Employee getEmployeeById(Long id) {
        // Logic to retrieve an employee by ID from the database
        return employeeRepository.findById(id).orElse(null);
    }

    public Employee createEmployee(Employee employee) {
        // Logic to create a new employee in the database
        return employeeRepository.save(employee);
    }

    public Employee updateEmployee(Long id, Employee employeeDetails) {
        // Logic to update an existing employee in the database
        Employee employee = employeeRepository.findById(id).orElse(null);
        if (employee != null) {
            employee.setFirst_name(employeeDetails.getFirst_name());
            employee.setLast_name(employeeDetails.getLast_name());
            employee.setEmail(employeeDetails.getEmail());
            employee.setPhone_number(employeeDetails.getPhone_number());
            employee.setHire_date(employeeDetails.getHire_date());
            employee.setJob_title(employeeDetails.getJob_title());
            employee.setSalary(employeeDetails.getSalary());
            return employeeRepository.save(employee);
        }
        return null;
    }

    public void deleteEmployee(Long id) {
        // Logic to delete an employee by ID from the database
        employeeRepository.deleteById(id);
    }
    
}
