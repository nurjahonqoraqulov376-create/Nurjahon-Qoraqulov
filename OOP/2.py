'''
1) Encapsulation
2) Inheritance
3) Polymorphism
4) Abstraction
'''


#
# class Employee:
#     def __init__(self, name,salary):
#         self.name = name # public
#         self.__salary = salary # private
#
#     def get_salary(self):
#         return self.__salary
#
#     def set_salary(self,new_salary):
#         self.__salary = new_salary
#
#
# john = Employee("John",4000)
#
#
# john.set_salary(6000)
# print(john.get_salary())


class Employee:
    def __init__(self, name, color, reg_number,owner):
        self.name = name
        self.color = color
        self.__reg_number = reg_number
        self.__owner = owner

      # Getter or Read Only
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

print(Car.reg_number)


# name , color , reg_number, owner : str
