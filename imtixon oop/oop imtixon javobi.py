class Employee:
    def __init__(self, name, color, reg_number,owner):
        self.name = name
        self.color = color
        self.__reg_number = reg_number
        self.__owner = owner

    def color(self):
        return self.color

    def color(self, new_color):
        self.color = new_color
    @property
    def reg_number(self):
        return self.reg_number

    def reg_number(self, new_reg_number):
        self.__reg_number = new_reg_number

    def __str__(self):
        return self.name

Car = Employee("BMW", "qizil","01 X 101 XX" ,"Nurjahon")

Car.color = "yashil"
Car.reg_number = "01 X 202 XX"

print(Car.color)
print(Car.reg_number)

