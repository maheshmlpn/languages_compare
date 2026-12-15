from decimal import Decimal
from typing import Annotated

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    StringConstraints,
    field_serializer,
    field_validator,
)
from pydantic.alias_generators import to_camel

Email = Annotated[str, StringConstraints(
        min_length=2, 
        max_length=100, 
        pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$"
    )
]

class EmployeeDTO(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        extra="forbid",
        populate_by_name=True,
    )

    id: int = Field(..., description="The unique identifier of the employee")
    first_name: str = Field(..., description="The first name of the employee")
    last_name: str = Field(..., description="The last name of the employee")
    email: str = Field(..., description="The email address of the employee")
    phone_number: str = Field(..., description="The phone number of the employee")
    hire_date: str = Field(..., description="The hire date of the employee in YYYY-MM-DD format")
    job_title: str = Field(..., description="The job title of the employee")
    salary: Decimal = Field(ge=0, max_digits=11, decimal_places=2, allow_inf_nan=False, description="The salary of the employee")

    @field_validator("email")
    def validate_email(cls, value):
        if "@" not in value:
            raise ValueError("Invalid email address")
        return value.lower()

    @field_serializer("salary")
    def serialize_salary(self, value):
        return f"${value:,.2f}"