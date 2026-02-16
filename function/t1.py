# 2. Write a python program to take two numbers as input now find summation, 
#subtraction, multiplication and division of two numbers. 



def add(x,y):
 return(x+y)

def sub(x,y):
 return(x-y)

def mul(x,y):
 return(x*y)

def div(x,y):
 return(x/y)

num1=int(input("Enter value: "))
num2=int(input("Enter value: "))

a=add(num1,num2)
s=sub(num1,num2)
m=mul(num1,num2)
d=div(num1,num2)


print("addition",a)
print("Subtraction",s)
print("multiplication",m)
print("dividion",d)