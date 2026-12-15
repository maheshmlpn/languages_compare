from fastapi import APIRouter, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from emp_mgmt_python.database.employee_db_context import EmployeeDBContext
from emp_mgmt_python.models.employee_dto import EmployeeDTO

employee_db = EmployeeDBContext()

router = APIRouter(prefix="/api/v1/emp", tags=["EMPLOYEE"])

def to_employee(row):
    return EmployeeDTO(
        id=row.id,
        first_name=row.first_name,
        last_name=row.last_name,
        email=row.email,
        phone_number=row.phone_number,
        hire_date=row.hire_date,
        job_title=row.job_title,
        salary=row.salary
    )

@router.get("/health")
def health_check():
    with employee_db.db.engine.connect() as connection:
        connection.execute(text("SELECT 1 FROM employees limit 1"))
    return {"status": "healthy"}

@router.get("/get_employees")
def get_employees():
    with employee_db.db.engine.connect() as connection:
        result = connection.execute(text("SELECT * FROM employees"))
        employees = [to_employee(row) for row in result]
    return {"employees": employees}

@router.post("/add_employee")
def add_employee(employee: EmployeeDTO):
    with employee_db.db.engine.begin() as connection:
        try:
            connection.execute(
                text("""
                    INSERT INTO employees (first_name, last_name, email, phone_number, hire_date, job_title, salary)
                    VALUES (:first_name, :last_name, :email, :phone_number, :hire_date, :job_title, :salary)
                """),
                {
                    "first_name": employee.first_name,
                    "last_name": employee.last_name,
                    "email": employee.email,
                    "phone_number": employee.phone_number,
                    "hire_date": employee.hire_date,
                    "job_title": employee.job_title,
                    "salary": float(employee.salary)
                }
            )   
        except SQLAlchemyError as e:
            raise HTTPException(status_code=400, detail=f"Error adding employee: {str(e)}")
        
    return {"message": "Employee added successfully"}