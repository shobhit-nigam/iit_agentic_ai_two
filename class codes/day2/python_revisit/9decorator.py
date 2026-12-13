from pydantic import BaseModel , field_validator

class Customer :
    name : str
    age : int 

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def validate_age (cls, value) :
        if value < 18:
            raise ValueError("customer must be 18 or older") 
        return value

    def __str__(self):
        return f"customer(name={self.name}, age={self.age})"

objc = Customer(name="John Doe", age=15) 

print(objc)