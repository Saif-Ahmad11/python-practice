#13. Write a python program to print series of prime numbers in given range. Range 
#must be created by taking input from user.


start=int(input("Enter Starting range:"))
end=int(input("Enter ending range:"))

print("Prime numbers between",start,"to",end,"are: ")

for num in range(start, end+1):
 if num>1:
  is_prime=True
  for i in range(2,num):
    if num%i==0:
      is_prime=False
      break
  if is_prime:
   print(num,end=' ')
 
 
 


 

  