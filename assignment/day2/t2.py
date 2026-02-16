#2. Write a python program to find greatest number in two numbers.


a=int(input("Enter first value: "))
b=int(input("Enter second value: "))
if a>b:
 print(a," is greater than", b)
elif b>a:
 print(b, "is greater than", a)
else:
 print("both are equal")