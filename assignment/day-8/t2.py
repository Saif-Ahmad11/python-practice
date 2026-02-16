'''2. Write a program in python to take a string as input. Now check given string is palindrome or not. '''

str= input("Enter String here:")
sen=str.lower()
if sen==sen[::-1]:
 print("Palindrome")
else:
 print("Not palindrome")    
