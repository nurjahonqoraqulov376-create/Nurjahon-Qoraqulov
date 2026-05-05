lugat = {
    "hello": ["salom"],
    "world": ["dunyo"],
    "apple": ["olma"],
    "car": ["mashina",],
    "house": ["uy"],
    "book": ["kitob","ona tili","adabiyot","biologiya"],
    "boy": ["o'g'il bola", "erkak", "yigit"],
    "girl": ["qiz", "qiz bola"],
    "friend": ["do'st", "yaqin"],
    "game": ["o'yin"],
}

print("Lug'atdagi inglizcha → o'zbekcha so'zlar:")
for eng, uz_list in lugat.items():
    print(f"{eng} → {', '.join(uz_list)}")

print("\nTarjimaga tayyorman!\n")

while True:
    soz = input("So'zni kiriting (chiqish uchun 'exit'): ").lower()

    if soz == "exit":
        print("Tarjimon yakunlandi.")
        break

    if soz in lugat:
        print("O'zbekcha tarjimasi:", ", ".join(lugat[soz]))

    else:
        topildi = False
        for eng, uz_list in lugat.items():
            if soz in uz_list:
                print("Inglizcha tarjimasi:", eng)
                topildi = True
                break

        if not topildi:
            print("Bu so'z lug'atda topilmadi.")