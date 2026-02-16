#6. Write a python program to find factorial of given number using ‘Recursion’. 


def fact(n):
 if n==0 or n==1:
  return 1
 elif n<0:
  print("negative value")
 else:
  return n*fact(n-1)

a=int(input("Enter value:"))

result=fact(a)
print("Factorial:",result)




































