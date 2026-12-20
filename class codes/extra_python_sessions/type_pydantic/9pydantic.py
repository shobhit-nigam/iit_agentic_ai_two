from pydantic import BaseModel


class Employee(BaseModel):
    name: str
    age: int
    salary: float


e1 = Employee(
    name="John",
    age="25",
    salary="50000.50"
)

print(e1)

print(type(e1.age))