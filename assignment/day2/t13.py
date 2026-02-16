#14. Write a python program to print Fibonacci series up to n terms, where value of n is 
#entered by user. 

def fib(n):
 if n==0:
  return 0
 elif n==1:
  return 1
 else: 
  return fib(n-1)+fib(n-2)

a= int(input("Enter value:"))
result=fib(a)
print(result)
  