#3. Write a program in python to search a substring in given string.
str=input("Enter String:")
substr=input("Enter substring you want to search:")
# if substr in str:
#     print("Substring is avalable")
# else:
#     print("Not avalable")  

for i in str:
    if substr in str:
     print("Substring is avalable")
     break
    else:
     print("Not avalable")
     break   