#2. Write a python program to create a function calc(), write code to find summation, 
#subtraction, multiplication and division and return result in form of list. Now test 
#calc() function. 

def calc(x,y):
 add=x+y
 sub=x-y
 mul=x*y
 div=x/y
 return[ add, sub, mul,div ]

a=int(input("Enter value: "))
b=int(input("Enter value: "))

result=calc(a,b)
print(result)

