""" Abstraction
 1.Abstraction is a core principle of OOP which includes hiding nnecessory information and showing only necessory information.

 2.
 In python abstraction is achieved by using Abstract Base Class and abstract method.

"""
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def peri(self):
        pass
class Ractangle(Shape):
    def __init__(self,l,b):
        self.l=l
        self.b=b
    def area(self):
        return self.l*self.b
    def peri(self):
        return 2*(self.b*self.l)    
class Circle(Shape):
    def __init__(self,r):
        self.r=r
    def area(self):
        return 3.14*self.r
    def peri(self):
        return 2*3.14*self.r     
cir=Circle(3)
print("Area Of Circle:",cir.area())    
print("Perimeter Of Circle:",cir.peri())  

rac=Ractangle(3,4)
print("Area Of Ractangle:",rac.area())    
print("Perimeter Of Ractangle:",rac.peri())    