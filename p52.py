class Cuboid:
    def __init__(self,l,b,h):
        self.l=l
        self.b=b
        self.h=h
    def cvol(self):
        return self.l*self.b*self.h

x=int(input("Enter l:"))
y=int(input("Enter b:"))
z=int(input("Enter h:"))
c=Cuboid(x,y,z)   
print("Volume of cuboid:",c.cvol()) 

        