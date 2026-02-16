#8. Write a python program to create a module named mycalc. In mycalc module create 
#four functions add(), sub(), mult() and div() to find summation, subtraction, 
#multiplication and division respectively. Now import mycalc module and test these 
#functions. 

import mycalc

num1= int(input("Enter your first digit:"))
num2= int(input("Enter your second digit:"))

a=mycalc.add(num1,num2)
print("Addition:",a)

s=mycalc.sub(num1,num2)
print("Subtraction:",s)

m=mycalc.mul(num1,num2)
print("Multiplication:",m)

d=mycalc.div(num1,num2)
print("Division:",d)