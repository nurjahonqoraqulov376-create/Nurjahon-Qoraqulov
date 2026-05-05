class Person:
    def __init__(self,full_name,age,phone):
        self.full_name = full_name
        self.age = age
        self.__phone = phone

    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self,new_phone):
        if not isinstance(new_phone,str):
            raise TypeError("phone must be of type str")
        self.__phone = new_phone

ali = Person("Ali",22,"1111")
vali = Person("Vali",30,"2222")
rustam = Person("Rustam",44,"3333")

users = [ali,vali,rustam]

class Car:
    def __init__(self,name,car_reg_number,phone):
        self.name = name
        self.__car_reg_number = car_reg_number
        self.phone = phone

    @property
    def car_reg_number(self):
        return self.__car_reg_number

    @car_reg_number.setter
    def car_reg_number(self, new_car_reg_number):
        if not isinstance(new_car_reg_number, str):
            raise TypeError("car registration number must be of type str")
        self.__car_reg_number = new_car_reg_number

gentra = Car("Gentra","01X592HA","1111")
malibu = Car("Malibu","40A555AA","2222")
cobalt = Car("Cobalt","85X777XX","3333")

cars = [gentra,malibu,cobalt]

def get_car_by_car_reg_number(car_reg_number):
    for car in cars:
        if car_reg_number == car.car_reg_number:
            return car
    return None

def get_user_by_phone(phone):
    for user in users:
        if user.phone == phone:
            return user
    return None

def send_message():
    while True:
        car_number = input("Mashina raqamini kiriting: ")

        car = get_car_by_car_reg_number(car_number)

        if car is None:
            print("Mashina topilmadi, qayta kiriting.")
            continue

        user = None
        for person in users:
            if person.phone == car.phone:
                user = person
                break

        if user is None:
            print("Bu mashinaning egasi topilmadi")
            return

        print(f"{user.full_name} ga xabar yuborildi. Mashina: {car.name}")
        break
send_message()