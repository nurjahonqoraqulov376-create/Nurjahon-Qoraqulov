# class Car:
#     def __init__(self, name, color, price):
#         self.name = name
#         self.color = color
#         self.price = price
#
#     def __str__(self):
#         return f"{self.name} - {self.color} - {self.price}"
#
# gentra = Car("Gentra","black",15_000)
#
# class Person:
#     def __init__(self,name : str,age : int,car : Car):
#         self.name = name
#         self.age = age
#         self.car = car
#
#     def __str__(self):
#         return f"{self.name} - {self.age} - {self.car}"
#
#
# sherzod = Person(name = "Sherzod", age = 30, car = gentra)
#
# print(sherzod)


# class Product:
#     def __init__(self, name,description, price):
#         self.name = name
#         self.description = description
#         self.price = price
#
#
#     def __str__(self):
#         print("Str dunder method calling")
#         return f"{self.name} {self.description} {self.price}"
#
#
# iphone_16 = Product("Iphone 16","the best mobile phone",1200)
#
# print(iphone_16)


#
class Passport:
    def __init__(self,seria , number):
        self.seria = seria
        self.number = number

    def __str__(self):
        return f"{self.seria} {self.number}"

ali_passport = Passport("AB",1112233)



class Person:
    def __init__(self, name, age,passport : Passport):
        self.name = name
        self.age = age
        self.passport = passport

    def __str__(self):
        return f"{self.name} {self.age} {self.passport}"


ali = Person("Ali",22,ali_passport)


print(ali)
