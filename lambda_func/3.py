db : dict[str,str] = {
    ("hi","hello","how are you","what's up","howa"):("salom","assalom aleykum","somalekum",),
    "apple":"olma",
    "money":"pul",
    "bread":"non",
    "today":"bugun",
    "book":"kitob",
    ("essential","important","crucial"):("muhim","zarur"),
    "awesome":"ajoyib",
    "cousin":"taom"
}


def menu() -> str:
    print("en => uz : 1")
    print("uz => en : 2")
    print("Quit     : 3")
    return input("Choose language ?: ").lower()


def en_to_uz(word : str) -> str | tuple |  None:
    for key , item in db.items():
        if word in key:
            return item
    return None


def uz_to_en(word : str) -> str | tuple | None:
    for key , item in db.items():
        if word in item:
            return key
    return None


def run():
    while input("Do you wanna use translate ? : ").startswith('y'):
        choice = menu()

        if choice == "3":
            break

        elif choice == "1":
            word = input("word ... ")
            result : tuple | str | None = en_to_uz(word)
            if result is None:
                print("Not Found")
            else:
                print(result)

        elif choice == "2":
            word = input("word ... ")
            result : tuple | str | None = uz_to_en(word)
            if result is None:
                print("Not Found")
            else:
                print(result)

if __name__ == "__main__":

    run()