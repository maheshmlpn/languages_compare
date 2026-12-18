package com.language.compare.emp_mgmt_java.controller;

import java.util.List;

import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.bind.annotation.*;

import com.language.compare.emp_mgmt_java.model.Employee;
import com.language.compare.emp_mgmt_java.service.EmployeeService;

@RestController
public class EmployeeController {
    
    EmployeeService employeeService;

    EmployeeController(EmployeeService employeeService) {
        this.employeeService = employeeService;
    }

    @GetMapping("/employees")    
    public List<Employee> getAllEmployees() {
        // Logic to retrieve all employees from the database
        return employeeService.getAllEmployees();
    }  


    @GetMapping("/employees/{id}")
    public Employee getEmployeeById(@PathVariable Long id) {
        // Logic to retrieve an employee by ID from the database
        return employeeService.getEmployeeById(id);
    }

    @PostMapping("/employees")
    public Employee createEmployee(@RequestBody Employee employee) {
        // Logic to create a new employee in the database
        return employeeService.createEmployee(employee);
    }

    @PutMapping("/employees/{id}")
    public Employee updateEmployee(@PathVariable Long id, @RequestBody Employee employeeDetails) {
        // Logic to update an existing employee in the database
        return employeeService.updateEmployee(id, employeeDetails);
    }

    @DeleteMapping("/employees/{id}")
    public void deleteEmployee(@PathVariable Long id) {
        // Logic to delete an employee by ID from the database
        employeeService.deleteEmployee(id);
    }
}
