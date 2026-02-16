#hierachical inheritance

class Shape:
    def setValue(self,a):
        self.a=a
class Square(Shape):
    def area(self):
        return self.a*self.a
class Cube(Shape):
    def volume(self):
        return self.a*self.a*self.a
n=int(input("Enter your side:")) 

s=Square()
s.setValue(n)
print("Area of Square",s.area())
c=Cube()
c.setValue(n)
print("Volume of Cube",c.volume())