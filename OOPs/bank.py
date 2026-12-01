'''
# class bank
class bank:

    def __init__(self,acc_no,balc):
        self.acc_no = acc_no
        self.balc = balc

    def deposit(self,amt):
        self.balc = self.balc+amt
        print("Balance = ",self.balc)

b1 = bank(1234,10000)
b1.deposit(2000)


# DAY 6

# Class Calculation
class Calculation:

    def __init__(self,a,b):
        self.a = a
        self.b = b
    
    def add(self):
        print("The addition is",self.a+self.b)

    def sub(self):
        print("The subtraction is",self.a-self.b) 
    
    def mul(self):
        print("The multiplication is",self.a*self.b)
    
    def div(self):
        print("The division is",self.a/self.b)

c1 = Calculation(10,8)
c1.add()
c1.sub()
c1.mul()
c1.div()

# Class shape

import math
class shape: # parent class

    def calc_area():
        pass

    def calc_peri():
        pass

class Circle(shape): # child class

    def __init__(self,r):
        self.r = r

    def calc_area(self):
        print("The Area is ",math.pi * self.r * self.r)

    def calc_peri(self):
        print("The Perimeter is ",math.pi * self.r)

c2 = Circle(7)
c2.calc_area()
c2.calc_peri()

# class Animal - ineheritance

class Animal:

    def leggs():
        pass

    def getname():
        pass

class Dog(Animal):

    def __init__(self,legs,name):
        self.legs = legs
        self.name = name
            
    def leggs(self):
        return self.legs

    def getname(self):
        return self.name    

d1 = Dog(4,"dogesh bhai")
print(f"My dog name is {d1.getname()} and it has {d1.leggs()} legs")


# Class Company - super keyword

class Company:
    def get_company_name(self):
        print("In parent class company")
        return 'Google'

class Employee(Company):
    def info(self):
        # Calling the superclass method using super()function
        c_name = super() .get_company_name()
        print("Sonal works at", c_name)

# Creating object of child class
emp = Employee()
emp.info()
#emp.get_company_name()


# class carr - multilevel

class vehicle:

    def vinfo(self):
        print("in class vehicle")

class car(vehicle):

    def cinfo(self):
        print("in class car")

class sportscar(car):

    def sinfo(self):
        print("in car sports car")

car1 = sportscar()
car1.sinfo()
car1.cinfo()
car1.vinfo()

# class child - multiple

class mom:

    def minfo(self):
        print("in class mom")

class dad:

    def dinfo(self):
        print("in class dad")

class child(mom,dad):

    def cinfo(self):
        print("in class child inheritating mom nd dad")

c1 = child()
c1.minfo()
c1.dinfo()
c1.cinfo()

# class employee - multiple
class Person:
    def person_info(self, name, age):
        print('Inside Person class')
        print('Name:', name, 'Age:', age)

# Parent class 2
class Company:
    def company_info(self, company_name, location):
        print('Inside Company class')
        print('Name:', company_name, 'location:', location)

# Child class
class Employee(Person, Company):
    
    def __init__(self,name, age,company_name, location,salary,skill):
        self.name = name
        self.age = age
        self.company_name = company_name
        self.location = location
        self.salary = salary
        self.skill = skill
        
    def Employee_info(self):
        print('Inside Employee class')
        print('Salary:', self.salary, '\tSkill:', self.skill)

    def info(self):
        print(f"Myself {self.name},I'm {self.age} this year.I work in {self.company_name} at {self.location}. My salary is {self.salary} with {self.skill}.")

emp = Employee("izumi",21,"Riot","Mumbai Server","0VP","skill issue")

emp.info()


# class vehicle - hierarchichal inheritance
class Vehicle: #parent1
    def info(self):
        print("This is Vehicle")

class Car(Vehicle): #child 1
    def car_info(self, name):
        print("Car name is:", name)

class Truck(Vehicle):#child 2
    def truck_info(self, name):
        print("Truck name is:", name)

obj1 = Car()
obj1.info()
obj1.car_info('BMW')

obj2 = Truck()
obj2. info()
obj2. truck_info('Ford')
'''

#class student nad student managaement system
class Student:
    def init_(self, name,roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

        def display(self):
            print("Name:", self.name)
            print("oll Number:", self.roll_no)
            print("Marks:", self.marks)

class StudentManagementSystem:
    def init_(self):
        self.studentsList = []

    def add_stud(self,name,roll_no, marks):
        student = Student(name,roll_no, marks)
        self.studentsList.append(student)
        return True

    def display_stud(self):

        for student in self.studentsList:
            student.display()

def main():
        system = StudentManagementSystem()
        system.add_stud(1,"riya",34)
        system.display_stud()

if __name__ == "__main__":
    main()