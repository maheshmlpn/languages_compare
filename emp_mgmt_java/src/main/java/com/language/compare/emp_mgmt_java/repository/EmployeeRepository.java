package com.language.compare.emp_mgmt_java.repository;
import com.language.compare.emp_mgmt_java.model.Employee;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface EmployeeRepository extends JpaRepository<Employee, Long> {
}
