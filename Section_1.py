    # Section 1 — OOP (10 Marks)

#  Q1. Create a class Employee with: (3 Marks)
# • Private variable __salary = 50000
# • Method increment() fi salary += 10000
# • Method deduct() fi salary -= 5000
# • Method get_salary() fi print salary
# Create 2 objects and call all methods on both.

class Employee:
     __salary = 5000

     def increment(self):
         self.__salary+=10000

     def deduct(self):
         self.__salary-=5000
         

     def get_salary(self):
         print(self.__salary)

E1=Employee()
E2=Employee()
# Call with 1st object
E1.increment()
E1.deduct()
E1.get_salary()
# Call with 2nd object
E2.increment()
E2.deduct()
E2.get_salary()

# Q2. Create Abstract class Vehicle with: (4 Marks)
# • Abstract methods: start(), stop(), fuel_type()
# Create 3 child classes:
# • Car fi 'Car started' / 'Petrol'
# • Bike fi 'Bike started' / 'Petrol'
# • Tesla fi 'Tesla started' / 'Electric'
# Create objects and call all methods


from abc import ABC,abstractmethod

class Vehicle:
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

    @abstractmethod
    def fuel_type(self):
        pass

class Car(Vehicle):

    def start(self):
        print("Car started")

    def stop(self):
        print("Stop")

    def fuel_type(self):
        print("Petrol")

class Bike(Vehicle):
   
    def start(self):
        print("Bike started")

    def stop(self):
        print("Stop")

    def fuel_type(self):
        print("Petrol")

class Tesla(Vehicle):
    
    def start(self):
        print("Tesla started")

    def stop(self):
        print("Stop")

    def fuel_type(self):
        print("Electric")

C=Car()
C.start()
C.fuel_type()
print()
B=Bike()
B.start()
B.fuel_type()
print()
T=Tesla()
T.start()
T.fuel_type()
print()

# Q3. Create a Hybrid Inheritance program: (3 Marks)
# • Father: property(), business()
# • Son(Father): study()
# • Daughter(Father): dance()
# • GrandChild(Son, Daughter): gaming()
# Create object of GrandChild and call ALL methods

class Father:

    def property(self):
        print("Father has property")

    def business(self):
        print("Father is doing business")

class Son(Father):

    def study(self):
        print("Son like Study")

class Daughter(Father):

    def dance(self): 
        print("Dauther like Dance")

class GrandChild(Son , Daughter):

    def gaming(self):
        print("GrandChild like Gaming")

GC=GrandChild()
GC.property()
GC.business()
GC.study()
GC.dance()
GC.gaming()

