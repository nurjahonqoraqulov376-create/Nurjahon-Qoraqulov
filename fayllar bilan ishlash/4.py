import json

with open("user.json", "r") as file:
    json.dump(file, indent=4)

with open("user.json", "r") as file:
    oqilgan = json.load(file)

print(oqilgan)