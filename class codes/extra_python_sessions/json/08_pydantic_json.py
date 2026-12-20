from pydantic import BaseModel, Field, ValidationError
class Order(BaseModel):
    product: str
    quantity: int = Field(gt=0)
order = Order(product="Laptop", quantity=2)
print(order.model_dump())
data = order.model_dump_json()
print(data)
print(Order.model_validate_json(data))
print("-----------------------------")
order = Order(product="Laptop", quantity=-2)
data = order.model_dump_json()

try:
    Order.model_validate_json(data)
except ValidationError as error:
    print(error)
