import json
from datetime import date
employee = {"name": "Rahul", "joining_date": date(2026, 1, 15)}
try:
    print(json.dumps(employee))
except TypeError as error:
    print(error)
employee["joining_date"] = employee["joining_date"].isoformat()
print(json.dumps(employee))
