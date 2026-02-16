#Write a python program to find volume and surface area of cuboid. 
#v=l*b*h 
#sa=2*(l*b+b*h+h*l) 


l=float(input("Enter lenght:"))
b=float(input("Enter bight:"))
h=float(input("Enter height:"))

v=l*b*h
sa=2*(l*b+b*h+h*l) 

print("area of cuboid:", v)
print("surface area of cuboid:", sa)

