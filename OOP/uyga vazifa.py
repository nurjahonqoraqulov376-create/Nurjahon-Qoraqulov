from datetime import datetime

class Phone:
    def __init__(self, brand, model, storage, ram, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.ram = ram
        self.battery = battery
        self.created_at = datetime.now()

    def call(self, number):
        return f"{self.model} {number} raqamiga qo'ng'iroq qilmoqda"

    def charge(self):
        return f"{self.model} hozir quvvatlanmoqda"

    def info(self):
        return f"{self.brand} {self.model} | {self.storage}GB | {self.ram}GB RAM | {self.battery}mAh | Yaratilgan: {self.created_at}"

class Projector:
    def __init__(self, brand, resolution, brightness, ports, lamp_hours):
        self.brand = brand
        self.resolution = resolution
        self.brightness = brightness
        self.ports = ports
        self.lamp_hours = lamp_hours
        self.created_at = datetime.now()

    def turn_on(self):
        return f"{self.brand} proyektori yoqildi."

    def display(self, content):
        return f"{content} ekranga chiqarilmoqda."

    def status(self):
        return f"{self.brand} | {self.resolution} | {self.brightness} lumen | Yaratilgan: {self.created_at}"

class Product:
    def __init__(self, name, price, quantity, category, rating):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category
        self.rating = rating
        self.created_at = datetime.now()

    def buy(self, amount):
        if amount <= self.quantity:
            self.quantity -= amount
            return f"{amount} ta {self.name} sotib olindi."
        return "Yetarli mahsulot yo‘q."

    def discount(self, percent):
        self.price -= self.price * percent / 100
        return f"Yangi narx: {self.price}"

    def info(self):
        return f"{self.name} | {self.category} | ⭐ {self.rating} | Yaratilgan: {self.created_at}"

class Comment:
    def __init__(self, username, message, likes, date, is_edited):
        self.username = username
        self.message = message
        self.likes = likes
        self.date = date
        self.is_edited = is_edited
        self.created_at = datetime.now()

    def like(self):
        self.likes += 1
        return f"Like bosildi! Jami: {self.likes}"

    def edit(self, new_message):
        self.message = new_message
        self.is_edited = True
        return "Komment o'zgartirildi."

    def info(self):
        edited = " (tahrirlangan)" if self.is_edited else ""
        return f"{self.username}: {self.message}{edited} | Yaratilgan: {self.created_at}"

class SocialMedia:
    def __init__(self, platform, username, followers, posts, verified):
        self.platform = platform
        self.username = username
        self.followers = followers
        self.posts = posts
        self.verified = verified
        self.created_at = datetime.now()

    def upload_post(self, content):
        self.posts += 1
        return f"Post joylandi: {content}"

    def follow(self, count):
        self.followers += count
        return f"Follower qo'shildi! Jami: {self.followers}"

    def profile(self):
        ver = "✔️" if self.verified else ""
        return f"{self.username} {ver} | {self.platform} | {self.followers} followers | Yaratilgan: {self.created_at}"

phone1 = Phone("Apple", "iPhone 15", 256, 8, 4500)
print(phone1.info())
print(phone1.call("+998901234567"))
print(phone1.charge())

pr = Projector("Epson", "1080p", 3500, ["HDMI", "WIFI" , "USB"], 20000)
print(pr.status())
print(pr.turn_on())
print(pr.display("Darslik video"))

product1 = Product("AirPods Pro", 250, 10, "Elektronika", 4.8)
print(product1.info())
print(product1.buy(2))
print(product1.discount(10))

comment1 = Comment("Azizbek", "Zo‘r video ekan!", 12, "2026-03-04", False)
print(comment1.info())
print(comment1.like())
print(comment1.edit("Juda zo‘r video ekan!"))
print(comment1.info())

sm = SocialMedia("Instagram", "coder_uz", 12000, 150, True)
print(sm.profile())
print(sm.upload_post("Bugun yangi project boshladim!"))
print(sm.follow(500))
print(sm.profile())