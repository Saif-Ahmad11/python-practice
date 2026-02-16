'''9. Write a python program to create a dictionary by taking input from user. Now 
traverse elements of dictionary.'''

d={}
n=int(input("how many items you want to create in dictionary: "))
for i in range(n):
 key=input(f"Enter key {i+1}:")
 value=input(f"Enter value for {key}:")
 d[key]=value

print("\nDictionary:",d)

for b in d:
 print(f"key: {b},Value: {d[b]}")
 