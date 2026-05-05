from datetime import datetime


class Book:
    def __init__(self, name, muallifi, title):
        self.name = name
        self.muallifi = muallifi
        self.title = title
        self.created_at = datetime.now()
        self.is_available = True

    def info(self):
        status = "mavjud" if self.is_available else "ijarada"
        return f"{self.name} | {self.muallifi} | {self.title} | {status} | yaratilgan: {self.created_at}"

class LibraryApp:
    def __init__(self):
        self.books = []

    def add_book(self):
        name = input("Kitob nomi: ")
        author = input("Muallifi: ")
        title = input("sarlavhasi: ")
        new_book = Book(name, author, title)
        self.books.append(new_book)
        print(f"'{name}' qo‘shildi!")

    def get_all_books(self):
        if not self.books:
            print("kitoblar yo‘q.")
        else:
            for book in self.books:
                print(book.info())

    def update_book(self):
        old_name = input("o‘zgartiriladigan kitob nomi: ")
        for book in self.books:
            if book.name == old_name:
                new_name = input("yangi nom: ")
                new_author = input("yangi muallif: ")
                new_title = input("yangi sarlavha: ")

                if new_name:
                    book.name = new_name
                if new_author:
                    book.muallifi = new_author
                if new_title:
                    book.title = new_title
                print(f"'{old_name}' yangilandi!")
                return
        print("kitob topilmadi.")

    def delete_book(self):
        name = input("o‘chiradigan kitob nomi: ")
        for book in self.books:
            if book.name == name:
                self.books.remove(book)
                print(f"'{name}' o‘chirildi!")
                return
        print("kitob topilmadi.")

    def run(self):
        while True:
            print("""
------ BOOK CRUD ------
1) kitob qo‘shish
2) kitoblarni ko‘rish
3) kitob yangilash
4) kitob o‘chirish
5) chiqish
""")
            choice = input("Tanlang: ")
            if choice == "1":
                self.add_book()
            elif choice == "2":
                self.get_all_books()
            elif choice == "3":
                self.update_book()
            elif choice == "4":
                self.delete_book()
            elif choice == "5":
                print("dasturdan chiqildi.")
                break
            else:
                print("noto‘g‘ri tanlov!")
LibraryApp().run()