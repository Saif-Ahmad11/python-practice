#4. Write a python program to create a list of five students by taking input from user. 
#Now display name of students in ascending and descending order. 

name=[]
print("Enter five names in list:")
for i in range(5):
 n=input() 
 name.append(n)
print("Before sorting:",name)
name.sort()
print("ascending order:",name)
name.sort(reverse=True)
print("Descending order:",name) 


