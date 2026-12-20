import json

employee = {
    "name": "Rahul",
    "age": 25,
    "skills": ["Python", "SQL"]
}

with open("employee.json", "w") as file:

    json.dump(employee, file, indent=4)

print("Data saved successfully")