import json
from urllib.request import urlopen
abc = "https://jsonplaceholder.typicode.com/users/1"
with urlopen(abc, timeout=10) as response:
    data = response.read().decode("utf-8")
user = json.loads(data)
print(user["name"])
print(user["email"])
