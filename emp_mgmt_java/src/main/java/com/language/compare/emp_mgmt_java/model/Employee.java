package com.language.compare.emp_mgmt_java.model;

import java.util.Date;
import lombok.AllArgsConstructor;
import lombok.Data;

@Data
@AllArgsConstructor
public class Employee {
    int id;
    String first_name;
    String last_name;
    String email;
    String phone_number;
    Date hire_date;
    String job_title;
    Float salary;
}
