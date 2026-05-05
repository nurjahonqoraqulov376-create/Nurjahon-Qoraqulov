import json
from json.decoder import JSONDecodeError

def load_users(file_path):
    try:
        with open(file_path, 'r') as file:
            return json.load(file)
    except (FileNotFoundError, JSONDecodeError):
        return []

def create_user(file_path):
    users = load_users(file_path)

    user = {
        "username": input("Username: "),
        "password": input("Password: "),
        "is_active": True
    }

    users.append(user)

    with open(file_path, 'w') as file:
        json.dump(users, file, indent=4)

    print("Foydalanuvchi qo'shildi!")

def read_users(file_path):
    users = load_users(file_path)
    print("\nBarcha foydalanuvchilar")
    for user in users:
        print(user)

def update_user(file_path, username):
    users = load_users(file_path)
    found = False

    for user in users:
        if user["username"] == username:
            print("Yangi ma'lumotlarni kiriting:")
            user["password"] = input("New password: ")
            user["is_active"] = input("Is active (True/False): ") == "True"
            found = True
            break

    if found:
        with open(file_path, 'w') as file:
            json.dump(users, file, indent=4)
        print("Foydalanuvchi yangilandi!")
    else:
        print("Bunday username topilmadi!")

def delete_user(file_path, username):
    users = load_users(file_path)
    new_users = [u for u in users if u["username"] != username]

    if len(users) == len(new_users):
        print("Bunday user yo'q!")
        return

    with open(file_path, 'w') as file:
        json.dump(new_users, file, indent=4)

    print("Foydalanuvchi o‘chirildi!")

def run():
    file_path = "data.json"

    while True:
        print("""
------ USER CRUD ------
1) Create user
2) Read users
3) Update user
4) Delete user
5) Exit
        """)
        choice = input("Tanlang: ")

        if choice == "1":
            create_user(file_path)
        elif choice == "2":
            read_users(file_path)
        elif choice == "3":
            username = input("Username: ")
            update_user(file_path, username)
        elif choice == "4":
            username = input("Username: ")
            delete_user(file_path, username)
        elif choice == "5":
            print("Dasturdan chiqildi.")
            break
        else:
            print("Noto'g'ri tanlov!")


run()
