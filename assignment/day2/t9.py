#9. Write a python program to find sum of digits of given number. 

#using while loop

num= int(input("Enter Number: "))
sum=0
i=1
while i<=num:
 sum= sum+i
 i=i+1
print("Sum of digits: ",sum)
 




#using for loop
num= int(input("Enter Number: "))
sum=0
for i in range(1,num+1):
 sum=sum+i
print("Sum of digits: ",sum)