#4. Write a python program to take coordinates of a point as input and determine its quadrant.

x=float(input("Enter x coordinates: "))
y=float(input("Enter y coordinates: "))

if x>0 and y>0:
 print("ponit lies in first quadrant")
elif x<0 and y>0:
 print("point lies in second quadrant")
elif x<0 and y<0:
 print("point lies in third quadrant")
elif x>0 and y<0:
 print("point lies in fouth quadrant")

elif x==0 and y==0:
 print("point lies at origin")
elif x==0:
 print("point lies on y axis")
elif y==0:
 print("point lies on x axis")




