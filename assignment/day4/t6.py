'''6. Write a python program to find number of occurrences of each vowel present in the 
given string? '''



t=input("Enter your String:")
vowels= "aeiou"
t=t.lower()

for v in vowels:
 print(v,"=",t.count(v))