class Ractangle:
    def __init__(self,l,b):
        self.l=l
        self.b=b
    def rarea(self):
        return self.l*self.b
    def rperi(self):
        return (2*(self.l+self.b))    
    
l=int(input("Enter length ="))
b=int(input("Enter breath ="))
e=Ractangle(l,b)
print("Area =",e.rarea())
print("Perimeter =",e.rperi())    
        