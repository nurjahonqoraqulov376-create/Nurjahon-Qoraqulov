import json
from json.decoder import JSONDecodeError

def load_books(file_path):
    try:
        with open(file_path, 'r') as file:
            return json.load(file)
    except (FileNotFoundError, JSONDecodeError):
        return []

def create_book(file_path):
    books = load_books(file_path)

    book = {
        "book name": input("name: "),
        "is_active": True
    }

    books.append(book)

    with open(file_path, 'w') as file:
        json.dump(books, file, indent=4)

    print("kitob qo'shildi!")

def read_book(file_path):
    users = load_books(file_path)
    print("\nBarcha kitoblar o'chirildi")
    for user in users:
        print(user)

def update_book(file_path, bookname):
    book = load_books(file_path)
    found = False

    for book in bookname:
        if book["book"] == bookname:
            print("yangi ma'lumotlarni kiriting:")
            book=input("New book: ")
            found = True
            break

    if found:
        with open(file_path, 'w') as file:
            json.dump(book, file, indent=4)
        print("kitob yangilandi!")
    else:
        print("bunday kitob topilmadi!")

def delete_book(file_path, bookname):
    book = load_books(file_path)
    new_book = [u for u in book if u["bookname"] != bookname]

    if len(book) == len(new_book):
        print("bunday kitob yo'q!")
        return

    with open(file_path, 'w') as file:
        json.dump(new_book, file, indent=4)

    print("kitob o‘chirildi!")

def run():
    file_path = "data.json"

    while True:
        print("""
------  BOOK MENYU ------
1) create book
2) read books
3) update book
4) delete book
5) exit
        """)
        choice = input("Tanlang: ")

        if choice == "1":
            create_book(file_path)
        elif choice == "2":
            read_book(file_path)
        elif choice == "3":
            username = input("bookname: ")
            update_book(file_path, username)
        elif choice == "4":
            username = input("bookname: ")
            delete_book(file_path, username)
        elif choice == "5":
            print("dasturdan chiqildi.")
            break
        else:
            print("noto'g'ri tanlov!")

run()