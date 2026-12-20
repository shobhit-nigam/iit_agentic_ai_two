from pydantic import BaseModel


class Employee(BaseModel):
    name: str
    age: int


employee = Employee(
    name="John",
    age=25
)

print(employee.model_dump())

print(employee.model_dump_json())