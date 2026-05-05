class Transport:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed

    def info(self):
        return f"{self.name} {self.speed} km/h tezlikda harakatlanadi."

class Car(Transport):
    def __init__(self, name, speed, doors):
        super().__init__(name, speed)
        self.doors = doors

    def info(self):
        return f"{self.name} {self.speed} km/h, {self.doors} eshikli avtomobil."

class Bike(Transport):
    def __init__(self, name, speed, type_bike):
        super().__init__(name, speed)
        self.type_bike = type_bike

    def info(self):
        return f"{self.name} {self.speed} km/h, turi: {self.type_bike}."

car = Car("Gentra", 180, 4)
bike = Bike("Yamaha", 120, "Sport")

print(car.info())
print(bike.info())