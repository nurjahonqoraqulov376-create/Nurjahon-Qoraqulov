import json

with open('data.json', 'r') as f:
    users: list[dict[str, str | bool]] = json.load(f)
new_users = users.copy()

user = {
    "username": "Tom",
    "is_active": True,
    "password": "admin123"
}

new_users = new_users + [user]

with open('data.json', 'w') as f:
    json.dump(new_users, f, indent=4)
    print("User successfully added")