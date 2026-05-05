with open("text.txt", "r") as file:
    data = file.read()

qator_soni = data.count("\n") + 1 if data else 0
soz_soni = len(data.split())
harf_soni = len(data.replace(" ", "").replace("\n", ""))

print("Qatorlar soni:", qator_soni)
print("So'zlar soni:", soz_soni)
print("Harflar soni:", harf_soni)