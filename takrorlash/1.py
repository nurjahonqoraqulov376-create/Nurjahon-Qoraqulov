class Person:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __add__(self, other):
        return self.age + other.age

    def __sub__(self, other):
        return self.age - other.age

    def __mul__(self, other):
        return self.age * other.age

    def __truediv__(self, other):
        return self.age / other.age

    def __pow__(self, power):
        return self.age ** power

    def __eq__(self, other):
        return self.age == other.age

    def __len__(self):
        return len(self.name)

    def __bool__(self):
        return self.age >= 18

    def __str__(self):
        return f'{self.name} {self.age}'

john = Person("John", 35)
ann = Person("Ann", 15)

print("bool(john):", bool(john))
print("len(john):", len(john))
print("john + ann:", john + ann)
print("john - ann:", john - ann)
print("john * ann:", john * ann)
print("john / ann:", john / ann)
print("john ** 2:", john ** 2)

print("ID john:", id(john))
print("ID ann:", id(ann))