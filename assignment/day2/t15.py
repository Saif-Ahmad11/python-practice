#15. Write a python program to check given number is Armstrong or not. 

num= int(input("Enter number you want to check:"))
s=num
length=len(str(num))
sum=0

for i in str(num):
 sum=sum+int(i)**length

if sum==num:
 print(num,"is armstrong num:")
else:
 print(num,"is not armstrong")
