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
}
