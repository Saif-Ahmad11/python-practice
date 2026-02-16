#3. Write a python program to find roots of quadratic equation ax2+bx+c=0.
#root1=(-b+math.sqrt(b*b-4*a*c))/(2*a)
#root2=(-b-math.sqrt(b*b-4*a*c))/(2*a)

import math

a=float(input("Enter coeficient of a: ")) 
b=float(input("Enter coeficient of b: "))
c=float(input("Enter coeficient of c: "))

D=b**2-4*a*c

if D>=0:
 root1=(-b+math.sqrt(b*b-4*a*c))/(2*a)
 root2=(-b-math.sqrt(b*b-4*a*c))/(2*a)
 print("roots of quadratic equation: ", root1 , "and ",root2)
else:
 print("Roots are imaginary")
 


 
 
	