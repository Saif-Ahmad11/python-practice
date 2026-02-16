#3. Write a python program to create a list of ten numbers by taking input from user 
#named AR. Now copy even numbers in list EAR and odd numbers in list OAR. Now 
#display elements of EAR and OAR. 


AR=[]
print("Enter ten numbers in list:")
for i in range(10):
 n=float(input())
 AR.append(n)

EAR=[]
OAR=[]

for i in range(10):
 if AR[i]%2==0:
  EAR.append(AR[i])

 else:
  OAR.append(AR[i])

print(" Even no.:",EAR)
print("odd no.:",OAR)
