import json

data = '''
{
    "customer": "Rahul",
    "items": [
        {"product": "Laptop", "quantity": 2},
        {"product": "Mouse", "quantity": 3}
    ]
}
'''
order = json.loads(data)
print(order["items"][0]["quantity"])
print("--------------------")
order["items"][0]["quantity"] = 4
for item in order["items"]:
    print(item["product"], item["quantity"])
