import json
data = [{'Nome': 'Lucas','Idade': 20}]

with open ("data.json", "w") as f:
    data = json.dump(data, f)

with open ("data.json", "r") as f:
    data = json.load(f)
print(data)