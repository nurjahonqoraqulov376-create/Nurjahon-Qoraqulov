from library.file_manager import JsonFileManager

class Book:
    file_manager = JsonFileManager('data/books.json')

    def __init__(self, title, author, pages, is_read=False):
        self.title = title
        self.author = author
        self.pages = int(pages)
        self.is_read = is_read
        self.formatted_title = self.format_title(title)

    @staticmethod
    def format_title(title):
        title = title.lower().strip()
        return title.replace(" ", "_")

    @classmethod
    def input_book(cls):
        title = input("Kitob nomi: ")
        author = input("Muallif: ")
        pages = input("Sahifalar soni: ")
        return cls(title, author, pages)

    @classmethod
    def show_books(cls):
        books = cls.file_manager.read_json()
        if not books:
            print("Kitoblar topilmadi.")
            return

        for i, b in enumerate(books, start=1):
            status = "✔" if b["is_read"] else "✘"
            print(f"{i}) Nomi: {b['title']}, Muallif: {b['author']}, Sahifalar: {b['pages']}, Holat: {status}")

    @classmethod
    def mark_as_read(cls):
        name = input("O‘qilgan deb belgilamoqchi bo‘lgan kitob nomi: ")
        formatted = cls.format_title(name)

        books = cls.file_manager.read_json()
        found = False

        for b in books:
            if b["formatted_title"] == formatted:
                b["is_read"] = True
                found = True

        if found:
            cls.file_manager.write_json(books)
            print("Kitob o‘qilgan deb belgilandi.")
        else:
            print("Kitob topilmadi.")

    @classmethod
    def delete_book(cls):
        name = input("O‘chirmoqchi bo‘lgan kitob nomi: ")
        formatted = cls.format_title(name)

        books = cls.file_manager.read_json()
        new_books = [b for b in books if b["formatted_title"] != formatted]

        if len(new_books) == len(books):
            print("Kitob topilmadi.")
        else:
            cls.file_manager.write_json(new_books)
            print("Kitob o‘chirildi.")

    @classmethod
    def clear_all(cls):
        cls.file_manager.write_json([])
        print("Barcha kitoblar tozalandi.")

    @property
    def dict(self):
        return {
            'title': self.title,
            'author': self.author,
            'pages': self.pages,
            'is_read': self.is_read,
            'formatted_title': self.formatted_title
        }

    def add(self):
        if self.check_title(self.formatted_title):
            print("Bu kitob allaqachon mavjud.")
        else:
            self.file_manager.append_json(self.dict)
            print("Kitob muvaffaqiyatli qo‘shildi.")

    def check_title(self, title):
        books = self.file_manager.read_json()
        for b in books:
            if b["formatted_title"] == title:
                return True
        return False