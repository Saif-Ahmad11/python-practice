#1. Write a python program to create a list of ten numbers by taking input from user. 
#Now find sum and average of numbers. 

number=[]
print("Enter ten numbers in list:")
for i in range(0,10):
 n=int(input())
 number.append(n)

sum=0
for i in range(0,10):
 sum=sum+number[i]

avg=sum/10

print("Sum of numbers:", sum)
print("Average of numbers:", avg) 