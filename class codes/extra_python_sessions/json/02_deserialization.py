import json
data = '{"name": "Rahul", "age": 25, "active": true}'
employee = json.loads(data)
print(employee, type(employee))
print(employee["name"])
print(employee["age"] + 5)
