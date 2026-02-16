def search(x,y):
 if y in x:
  return x.index(y)
 else:
  return False

a=[9,76,85,2,5,4,3,0,1,5,6]
b=int(input("Enter digit, you want to search:"))

result=search(a,b)

if result is not False:
 print("indax no.:",result)
else:
 print("Number is not avilable in x")