#TODO : Inheritance


class Transport: # Parent class
    def __init__(self,
                 name,
                 year,
                 color,
                 gender,
                 phone_number,
                 ):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.gender = gender
        self.phone_number = phone_number

    def get_age(self):
        return self.age

    def __str__(self):
        return f"{self.first_name} {self.last_name} {self.age} {self.gender} {self.phone_number}"




class Teacher(Person): # Child class
    def __init__(self, first_name, last_name, age, gender, phone_number,salary,code):
        # super().__init__(first_name,last_name,age,gender,phone_number)
        Person.__init__(self, first_name, last_name, age, gender, phone_number)
        self.salary = salary
        self.code = code

    def __str__(self):
        return f"{self.first_name} {self.last_name} {self.age} {self.gender} {self.phone_number} {self.salary} {self.code}"

#
# john_teacher = Teacher("John","Doe",34,"male","+99893123124234",2000,"@!#EESDF#^ET$%TRDFG")
# print(john_teacher)


class Student(Person):
    def __init__(self, first_name, last_name, age, gender, phone_number,code,email):
        super().__init__(first_name,last_name,age,gender,phone_number)
        self.code = code
        self.email = email


tom_student = Student("Tom","Tom",44,"male","+99893123124234","@!#EESDF#^ET$%TRDFG","tom@gmail.com")

print(tom_student.email)
