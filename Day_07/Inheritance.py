import math
'''
class Shape():
    def cal_area(self):
        pass
    def cal_peri(self):
        pass

class Circle(Shape):
    def __init__(self,r):
        self.r = r
    def cal_area(self):
        return math.pi * r ** 2
    def cal_peri(self):
        return 2 * math.pi * r
    
r = float(input("Enter radius:"))
circle = Circle(r)
circle.cal_area()
circle.cal_peri()
print(f"Area of circle = {round(circle.cal_area(),2)}")
print(f"Perimeter of the circle = {round(circle.cal_peri(),2)}")
'''

'''
class Animal():
    def getName(self):
        pass
    def getNoOfLegs(self):
        pass

class Dog(Animal):
    def __init__(self,name,no_of_legs):
        self.name = name
        self.no_of_legs = no_of_legs
    def getName(self,name):
        return name
    def getNoOfLegs(self,legs):
        return legs

name = input("Enter name of the dog")
legs = 4

dog = Dog(name,legs)
dog.getName(name)
dog.getNoOfLegs(legs)
print(f"Name of the dog is {dog.getName(name)}")
print(f"No of legs dog has {dog.getNoOfLegs(legs)}")
'''
'''
class Company():
    def get_company_name(self):
        print("In the parent class")
        return "Google"
class Employee(Company):
    def info(self):
        c_name = super().get_company_name()
        print(f"Mrunal works at {c_name}")

employee = Employee()
employee.info()
# employee.get_company_name()
'''

#Multilevel Inheritance
'''
class Vehicle():
    def vehical_info(self):
        print("In vehical class")
class Car(Vehicle):
    def car_info(self):
        print("In car class")
class SportCar(Car):
    def sport_info(self):
        print("In sportcar class")

sc = SportCar()
sc.sport_info()
sc.car_info()
sc.vehical_info()
'''
'''
#Class mother, Class father inherit from mother and child inherit from father
class Mother():
    def mother(self):
        print("In Mother class")
class Father(Mother):
    def father(self):
        print("In Father class")
class Child(Father):
    def child(self):
        print("In Child class")

c = Child()
c.child()
c.father()
c.mother()
'''
'''
#Multiple Inheritance
class Person():
    def person_info(self,name,age):
        print("In Person class")
        print(f"Name = {name}, Age = {age}")
class Company():
    def company_info(self,company_name,location):
        print("In Company class")
        print(f"CompanyName = {company_name}, Location = {location}")
class Employee(Person,Company):
    def employee_info(self,salary,skill):
        print("In Employee class")
        print(f"Salary = {salary}, Skills = {skill}")

employee = Employee()
employee.employee_info(100000 , "Python")
employee.company_info("Google","USA")
employee.person_info("Mrunal",20)
'''
'''
#Hybrid Inheritance
class Vehicle():
    def vehical_info(self):
        print("In vehical class")
class Car(Vehicle):
    def car_info(self):
        print("In car class")
class Truck(Car):
    def truck_info(self):
        print("In truck class")
class SportCar(Truck,Vehicle):
    def sport_info(self):
        print("In sportcar class")


sc = SportCar()
sc.sport_info()
sc.car_info()
sc.vehical_info()
sc.truck_info()
'''

'''
#Hierarchy
class Vehicle():
    def vehical_info(self):
        print("In vehical class")
class Car(Vehicle):
    def car_info(self):
        print("In car class")
class SportCar(Vehicle):
    def sport_info(self):
        print("In sportcar class")

sc = SportCar()
sc.sport_info()

c = Car()
c.car_info()

sc.vehical_info()
c.vehical_info() 
'''

