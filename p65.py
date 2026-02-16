#abstraction method 

from abc import ABC,abstractmethod

class Shape(ABC):
    def Area(self):
        pass
    def Perimeter(self):
        pass

class Ractangle(Shape):
    def Area(self):
        return "Area = l*b"
    def Perimeter(self):
        return "Perimeter = 2*(l+b)"
    
obj=Ractangle()
print(obj.Area())    
print(obj.Perimeter())    