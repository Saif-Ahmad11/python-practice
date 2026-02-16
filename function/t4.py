#Write a python program to find volume and surface area of cuboid. 
#v=l*b*h 
#sa=2*(l*b+b*h+h*l)

def v(l,b,h):
 return l*b*h 
def sa(l,b,h):
 return 2*(l*b+b*h+h*l)

l= eval(input("Enter length:"))
b= eval(input("Enter breath:"))
h= eval(input("Enter height:"))

volume=v(l,b,h)
s_area=sa(l,b,h)

print("Volume:",volume)
print("Surface Area:",s_area)