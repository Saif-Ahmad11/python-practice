"""
Docstring for python by Asif Sir.file_handling

open()
read()
write()
close()
"""


#file creation(writing)
# file=open("first.txt","w")
# file.write(""" ID= SPI-2023
# Name= Asif
# """)
# file.close()
# print("Operation Performed")

#file reading
# f=open("first.txt","r")
# print(f.read())
# f.close()
# print("Operation Performed")

# using with function
# with open("first.txt","r") as f:
#     data=f.read()
#     print(data)


#Append data in exiting file

with open("first.txt","a") as f:
    id=input("Enter id :")
    name=input("Enter name :")
    dep=input("Enter Department :")
    f.write(f"ID -{id}\nName : {name}\nDep : {dep}")
    print("Data Appended Successfully")
