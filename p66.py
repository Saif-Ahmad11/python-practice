#abstraction method 

from abc import ABC,abstractmethod

class Shape(ABC):  
    @abstractmethod            
    def Area(self,l,b): 
        pass
    @abstractmethod
    def Perimeter(self,l,b):
        pass

class Ractangle(Shape):        #method overriding
    def Area(self,l,b):
        return l*b
    def Perimeter(self,l,b):
        return 2*(l+b)

l=int(input("Enter length:"))    
b=int(input("Enter width:"))    
obj=Ractangle()
print(obj.Area(l,b))    
print(obj.Perimeter(l,b))    