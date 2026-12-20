import json
data = '{"name": "Rahul", "age": 25,}'
try:
    employee = json.loads(data)
    print(employee)
except json.JSONDecodeError as error:
    print("Invalid JSON:", error)
