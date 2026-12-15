from fastapi import APIRouter
from sqlalchemy import text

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