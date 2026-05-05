with open("students.txt", "a") as file:
    file.write("Ali\n")
    file.write("Vali\n")
    file.write("Sardor\n")
    file.write("Madina\n")
    file.write("Dilshod\n")

with open("students.txt", "r") as file:
    students = file.readlines()
print("O'quvchilar ro'yxati:")
for s in students:
    print(s.strip())
print("Jami o'quvchi soni:", len(students))
print()

with open("students.txt", "a") as file:
    file.write("Jasur\n")
    file.write("Kamola\n")
    file.write("Bekzod\n")

longest = max([s.strip() for s in students], key=len)
print("Eng uzun ism:", longest)
print("Uzunligi:", len(longest))
print()

long_names = [s.strip() for s in students if len(s.strip()) > 5]
with open("long_names.txt", "w") as file:
    for ism in long_names:
        file.write(ism + "\n")