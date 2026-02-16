#3. Write a python program to find area and perimeter of circle. 
#area=3.14*r*r 
#perimeter=2*3.14*r 

def area(r):
 return 3.14*r*r
def peri(r):
 return 2*3.14*r 

radius= eval(input("Enter radius:"))

a=area(radius)
p=peri(radius)
print("Area",a)
print("Perimeter",p)