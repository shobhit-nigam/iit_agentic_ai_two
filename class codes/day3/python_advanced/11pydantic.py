from pydantic import BaseModel

class Customer(BaseModel):
    name: str 
    age: int
    balance: float


objc = Customer(
    name="Alice",
    age=25,
    balance=1500
)

objd = Customer(
    name="Bob",
    age="hello",
    balance=1500
)

print(objc)
print(objd)