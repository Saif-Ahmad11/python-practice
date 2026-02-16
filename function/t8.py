#8. Write a python program to compute area of perimeter of rectangle. 
#area=l*b 
#perimeter=2*(l+b) 

def area(l,b):
 return l*b 
def peri(l,b):
 return 2*(l+b)

l= eval(input("Enter length:"))
b= eval(input("Enter breath:"))

print("Area:",area(l,b))
print("Perimeter:",peri(l,b))