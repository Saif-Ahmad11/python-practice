#6. Write a python program to calculate electricity bill based on following parameters:-
#Units Bill/unit
#1-150 2.40
#For next 151-300 3.00
#For next more than 300 3.20

n=eval(input("Enter your unit: "))
if n<=150:
 print("total bill:", n*2.40)
elif n>=151 and n<=300:
 print("total bill:", (n-150)*3.00+ 150*2.40)
else:
 print("total bill:",(n-300)*3.20+(150*3.00)+(150*2.40))