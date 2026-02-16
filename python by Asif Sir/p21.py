class Ractangle:
    def __init__(self, length,breath):
        self.length=length
        self.breath=breath
    def area(self):
        return self.length*self.breath
l=int(input("Enter length:"))
b=int(input("Enter brength:"))
obj= Ractangle(l,b)
print("Area of Ractangle =",obj.area())