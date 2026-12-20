from pydantic import BaseModel, Field, ValidationError


class Employee(BaseModel):
    name: str
    age: int = Field(ge=18, le=65)


try:

    employee = Employee(
        name="John",
        age=15
    )

    print("Employee created successfully")

except ValidationError as error:
    # logic for handlig this situation 
    print("Invalid employee data")
    print(error)


print("Application continues running")