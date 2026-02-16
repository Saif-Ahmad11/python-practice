#4. Write  a python program to create a function named substr(), in substr() function 
#pass a string and substring. If substring is presented in string then return true or 
#return false.

def substr(x,y):
 if y in x:
  return True
 else:
  return False

a=input("Enter String: ")
b=input("Enter String you want to search: ")

search=substr(a,b)
print(search)

