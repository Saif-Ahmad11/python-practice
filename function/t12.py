#4. Write a python program to take coordinates of a point as input and determine its 
#quadrant. 

def point(x,y):
 if x>0 and y>0:
  print("point lies in first coordinates")
 elif x<0 and y>0: 
  print("point lies in second coordinates")
 elif x<0 and y<0:
  print("point lies in third coordinates") 
 elif x>0 and y<0:
  print("point lies in fourth coordinates")
 elif x==0 and y==0:
  print("point lies at origin")
 elif x==0:
  print("point lies at y axis")
 else:
  print("point lies at x axis")

a= int(input("Enter first point:"))
b= int(input("Enter second point:"))

point(a,b)