#8. Write a python program to find factorial of given number.


#using for loop
a=int(input("Enter number: "))
fact=1
for i in range(1,a+1):
 fact=fact*i
print("factorial of",a,"is: ",fact)





#using while loop
a=int(input("Enter number: "))

fact=1
i=1
while i<=a:
 fact=fact*i
 i=i+1
print("factorial of",a,"is: ",fact)





