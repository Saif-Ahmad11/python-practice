#2. Write a python program to create a list of ten numbers by taking input from user. 
#Now check a number is presented in list or not. 

number=[]
print("Enter ten numbers in list:")
for i in range(10):
 n=float(input())
 number.append(n)


print("Enter number you want to check in list:")
check=float(input())

for i in range(10):
 if check==number[i]:
  print("Number is presented")  
  break
else:
 print("Number is not presented")

