'''4. Write a program in python to open a file for read operation. Also handle FileNotFoundError. '''

try:
 file= open("t1.py","r")
 content=file.read()
 print("File content:", content)
 file.close()
except FileNotFoundError:
 print("The file you are trying to read does not exist.")


