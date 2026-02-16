#3. Write a python program to find roots of quadratic equation ax2+bx+c=0. 
#root1=(-b+math.sqrt(b*b-4*a*c))/(2*a) 
#root2=(-b-math.sqrt(b*b-4*a*c))/(2*a)

import math
def root(a,b,c):
 d=b*b-4*a*c
 if d>0:
  root1=(-b+math.sqrt(b*b-4*a*c))/(2*a) 
  root2=(-b-math.sqrt(b*b-4*a*c))/(2*a)
  print("Roots are",root1,"and",root2)
 else:
  print("Roots are imaginary")

a=int(input("Enter cofficient of a:"))
b=int(input("Enter cofficient of b:"))
c=int(input("Enter cofficient of c:"))
 
result=root(a,b,c)
  
  