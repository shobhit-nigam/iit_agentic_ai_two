from pydantic import BaseModel, Field


class Employee(BaseModel):
    name: str
    age: int = Field(ge=18, le=65)
    salary: float = Field(gt=0) 


e1 = Employee(
    name="John",
    age=25,
    salary=-5000
)

print(e1)

print(type(e1.age))