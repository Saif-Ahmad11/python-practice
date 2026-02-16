"""OOPS-- Object Oriented Programming System is a machenism for software development. by using OOps we can make more secure, reliable softwares applications. It enchances the security and reusability.

There are classes and objects.
Pillers of OOPS:
    1. Encapsulation
    2. Inheritance
    3. Polymorphism
    4. Abstraction

Class- Class is a collection of data members and member functions.It is blueprint of Objects.
       it does not occupy memory when declared.
       Class is a collection of Objects.❌ 

Object- Object is an instance of a class. It has method and properties which were defined in the class.
        Memory is allocated when an object is created (instantiated).

Static/ class variables
Non-static varibale/Object/Instance variables
        

 """

# how to create class and objects

class Trainees():
    company= "Softpro India"
    def training(self):
        print("Training... startd....")

atul=Trainees()
print(atul.company)
atul.training()   

saif=Trainees()
print(saif.company)
saif.training()        