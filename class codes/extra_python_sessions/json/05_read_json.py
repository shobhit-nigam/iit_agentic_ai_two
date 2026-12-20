import json

with open("employee.json", "r") as file:

    employee = json.load(file)

print(employee)

print(employee["skills"])
