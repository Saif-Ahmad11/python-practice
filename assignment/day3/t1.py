#1. Write a python program to create two functions area() and peri() to find area and 
#perimeter of rectangle.


def area(x,y):
 return(x*y)

def peri(x,y):
 return(2*(x+y))


l=int(input("Enter lenght: "))
b=int(input("Enter breadth: "))

print("Area of ractangle: ",area(l,b))
print("Perimeter of ractangle: ",peri(l,b))
 