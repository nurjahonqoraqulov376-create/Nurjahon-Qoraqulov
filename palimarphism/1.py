# # print(len('hello'))
#
# # print(len([10,20,30]))
#
#
# # print(len((10,20,30,40)))
#
#
# class Animal:
#     def make_sound(self):
#         pass
#
#
#
# class Dog(Animal):
#     def make_sound(self):
#         print('Woof Woof')
#
#
# class Cat(Animal):
#     def make_sound(self):
#         print('Meow - Meow')
#
#
# class Duck(Animal):
#     def make_sound(self):
#         print('Quack - Quack')
#
#
# dog = Dog()
# cat = Cat()
# duck = Duck()
#
# # for animal in [dog, cat, duck]:
# #     animal.make_sound()
#
#
# def make_sound(obj):
#     return obj.make_sound()
#
# print(make_sound(cat))

class Shape: # Parent
    def __init__(self,name):
        self.name = name

    def area(self):
        print('Some Area')



class Rectangle(Shape):
    def __init__(self,name,width,height):
        super().__init__(name)
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height




class Circle(Shape):

    def __init__(self, name, r):
        super().__init__(name)
        self.r = r

    def area(self):
        PI = 3.14159
        return PI * self.r * self.r

class Triangle(Shape):
    def __init__(self, name, a, b):
        super().__init__(name)
        self.a = a
        self.b = b

    def area(self):
        return self.a * self.b / 2


rectangle = Rectangle('Rectangle',10,20)

circle = Circle('Circle',10)

triangle = Triangle('Triangle',10,20)

print(rectangle.area())
print(circle.area())
print(triangle.area())


