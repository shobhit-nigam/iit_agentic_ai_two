import json
employee = {
    "name": "Rahul", 
    "age": 25, 
    "active": True, 
    "manager": None
    }
data = json.dumps(employee)
print(employee, type(employee))
print(data, type(data))
print(json.dumps(employee, indent=4))
