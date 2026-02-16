#11. Write a python program to convert binary number to its decimal equivalent. 


num= input("Enter Number in 1 and 0(Binary form): ")
d=0

length=len(num)

for i in range(length):
 digit=int(num[i])
 d=d+digit*(2**(length-1-i))

print("Decimal number",d)

