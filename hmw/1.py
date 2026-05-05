# # # f = open("test.txt", "r")
# # # print(f.read())
# # f = open("db.txt", "w+")
# # f.write("salom nurjahon")
# # f.seek(0)
# # print(f.read())
# #
# import json
#
# malumot = {
#     "ism": "Nurjahon",
#     "yosh": 17,
#     "talaba": True,
#     "sevimli_mevalar": ["olma", "anor", "banan"],
#     "ballar": {"matematika": 95, "fizika": 88}
# }
#
# json_text = json.dumps(malumot, indent=4)
# print("📄 JSON matn (string):")
# print(json_text)
# print(type(json_text))
#
# python_dict = json.loads(json_text)
# print("\n🔹 JSON matndan qaytgan Python dict:")
# print(python_dict)
# print(type(python_dict))  # <class 'dict'>
#
# with open("data.json", "w") as f:
#     json.dump(malumot, f, indent=4)
#
# print("\n✅ Malumot data.json faylga yozildi")
#
# # 5️⃣ JSON fayldan o'qish
# with open("data.json", "r") as f:
#     fayldan_malumot = json.load(f)
#
# print("\n📂 Fayldan o'qilgan ma'lumot:")
# print(fayldan_malumot)
#
# print("\n🔹 Talabaning ismi:", fayldan_malumot["ism"])
# print("🔹 2-balli fani (fizika):", fayldan_malumot["ballar"]["fizika"])
# print("🔹 Sevimli mevalar:", ", ".join(fayldan_malumot["sevimli_mevalar"]))

import json

file_name = "oyin_natijalari.json"

# 1️⃣ Bo‘sh natijalar dictionary
natijalar = {}

print("🌟 Mini Savol-Javob O'yini 🌟")
foydalanuvchi = input("Ismingizni kiriting: ")

savollar = {
    "1. Python qaysi yilda yaratilgan?": "1991",
    "2. JSON nima?": "ma'lumot format",
    "3. HTML qaysi til bilan bog'liq?": "web"
}

ball = 0

for savol, togri_javob in savollar.items():
    javob = input(f"{savol} \nJavobingiz: ").strip()
    if javob.lower() == togri_javob.lower():
        print("✅ To'g'ri!")
        ball += 1
    else:
        print(f"❌ Noto'g'ri! To'g'ri javob: {togri_javob}")

natijalar[foydalanuvchi] = {
    "ball": ball,
    "savollar_soni": len(savollar)
}

with open(file_name, "w") as f:
    json.dump(natijalar, f, indent=4)

print(f"\n🎉 O'yin tugadi! Natijalar {file_name} faylga yozildi.")
print("📂 JSON fayl tarkibi:")
print(json.dumps(natijalar, indent=4))