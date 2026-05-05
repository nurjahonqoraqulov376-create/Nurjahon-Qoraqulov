import json
import os

FILE_PATH = "users.json"

def load_users():
    if not os.path.exists(FILE_PATH):
        return []
    with open(FILE_PATH, "r") as file:
        try:
            users = json.load(file)
            return users
        except json.JSONDecodeError:
            return []

def save_users(users):
    with open(FILE_PATH, "w") as file:
        json.dump(users, file, indent=4)

def create_user():
    users = load_users()
    name = input("Ism kiriting: ")
    age = input("Yosh kiriting: ")
    email = input("Email kiriting: ")

    user = {
        "name": name,
        "age": age,
        "email": email
    }
    users.append(user)
    save_users(users)
    print(f"{name} foydalanuvchi muvaffaqiyatli qo'shildi.\n")

def view_users():
    users = load_users()
    if not users:
        print("Hali foydalanuvchi yo'q.\n")
        return
    print("Foydalanuvchilar ro'yxati:")
    for idx, user in enumerate(users, start=1):
        print(f"{idx}. Ism: {user['name']}, Yosh: {user['age']}, Email: {user['email']}")
    print("")

def update_user():
    users = load_users()
    if not users:
        print("Hali foydalanuvchi yo'q.\n")
        return

    view_users()
    try:
        user_index = int(input("Qaysi foydalanuvchini yangilamoqchisiz? (raqam bilan): ")) - 1
        if user_index < 0 or user_index >= len(users):
            print("Noto'g'ri tanlov.\n")
            return
    except ValueError:
        print("Faqat raqam kiriting.\n")
        return

    user = users[user_index]
    print("Bo'sh qoldirsangiz, avvalgi qiymat saqlanadi.")
    name = input(f"Ism ({user['name']}): ") or user['name']
    age = input(f"Yosh ({user['age']}): ") or user['age']
    email = input(f"Email ({user['email']}): ") or user['email']

    users[user_index] = {
        "name": name,
        "age": age,
        "email": email
    }
    save_users(users)
    print(f"{name} foydalanuvchi muvaffaqiyatli yangilandi.\n")

def delete_user():
    users = load_users()
    if not users:
        print("Hali foydalanuvchi yo'q.\n")
        return

    view_users()
    try:
        user_index = int(input("Qaysi foydalanuvchini o'chirmoqchisiz? (raqam bilan): ")) - 1
        if user_index < 0 or user_index >= len(users):
            print("Noto'g'ri tanlov.\n")
            return
    except ValueError:
        print("Faqat raqam kiriting.\n")
        return

    deleted_user = users.pop(user_index)
    save_users(users)
    print(f"{deleted_user['name']} foydalanuvchi muvaffaqiyatli o'chirildi.\n")

def main():
    while True:
        print("===  MENYU REGISTER ===")
        print("1. Foydalanuvchi qo'shish")
        print("2. Foydalanuvchilarni ko'rish")
        print("3. Foydalanuvchi yangilash")
        print("4. Foydalanuvchi o'chirish")
        print("5. Chiqish")
        choice = input("Tanlovingiz: ")

        if choice == "1":
            create_user()
        elif choice == "2":
            view_users()
        elif choice == "3":
            update_user()
        elif choice == "4":
            delete_user()
        elif choice == "5":
            print("Dasturdan chiqildi.")
            break
        else:
            print("Noto'g'ri tanlov, qayta urinib ko'ring.\n")


if __name__ == "__main__":
    main()