#12. Write a python program to check given number is prime or not. 



num= int(input("Enter number: "))
if num<=1:
 print(num,"is not prime number")
else:
 for i in range(2,num):
  if num%i==0:
    print(num, "is not prime")
    break
 else:
    print(num, "is prime number")
  

