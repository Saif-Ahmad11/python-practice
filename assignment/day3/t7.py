#7. Write a python program to generate Fibonacci series up to n terms using ‘Recursion’. 


def fib(n):
 if n==0:
  return 0
 elif n==1:
  return 1
 else:
  return fib(n-1)+fib(n-2)

a=int(input("Enter digit:"))

result=fib(a)
print("Fibonacci number of",a,"is:",result)