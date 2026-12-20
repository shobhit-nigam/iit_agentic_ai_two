from pydantic import BaseModel


class Employee(BaseModel):
    name: str
    age: int
    salary: float


e1 = Employee(
    name="John",
    age="hello",
    salary=50000
)

print(e1)