package com.language.compare.emp_mgmt_java.service;

import org.springframework.stereotype.Service;
import java.util.List;
import java.util.ArrayList;
import com.language.compare.emp_mgmt_java.model.Employee;

@Service
public class EmployeeService {

    public List<Employee> getAllEmployees() {
        // Logic to retrieve all employees from the database
        List<Employee> employees = new ArrayList<Employee>();
        employees.add(new Employee(1L, "John", "Doe", "john.doe@example.com", "123-456-7890", new java.util.Date(), "Software Engineer", 75000.0f));
        employees.add(new Employee(2L, "Jane", "Smith", "jane.smith@example.com", "098-765-4321", new java.util.Date(), "Project Manager", 85000.0f));
        return employees;
    }  
}
