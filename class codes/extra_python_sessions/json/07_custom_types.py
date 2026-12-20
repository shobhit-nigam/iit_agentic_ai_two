import json
from datetime import date
employee = {
    "name": "Rahul", 
    "joining_date": date(2026, 1, 15)
    }
employee["joining_date"] = employee["joining_date"].isoformat()
print(json.dumps(employee))
