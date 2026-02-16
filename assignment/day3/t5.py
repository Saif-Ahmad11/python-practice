#5. Write a python program to create a function named rev(), in rev() function pass a 
#string and this function return reverse string. 

def rev(str):
 return str[::-1]

a=input("Enter String you want to print reverse: ")

s=rev(a)
print("Reverse String:",s)