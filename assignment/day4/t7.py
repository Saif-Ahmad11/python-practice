'''7. Write a python program to create a set of ten numbers by taking input from user. 
Now traverse set elements. '''

n=set()
num=int(input("how many items you want to create in set: "))
for i in range(num):
 a=int(input("Enter Number:"))
 n.add(a)

l=list(n)     #set are unorder so converted it into list
#l.reverse()
#print("Reverse Set:",l)

for a in l:
 print(f"Traversal Set:{a}")



 
 
print(type(n))