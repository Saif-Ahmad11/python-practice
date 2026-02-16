#5. Write a python program to find simple interest. 
#si=(p*n*r)/100 

def si(p,n,r):
 return (p*n*r)/100 

p= eval(input("Enter value:"))
n= eval(input("Enter value:"))
r= eval(input("Enter value:"))

print("Simple Interet:",si(p,n,r))
