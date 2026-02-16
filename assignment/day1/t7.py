#7. WAP to take number of days as input now display years , week and days e.g. if #user input 375 days then output will be 1 years, 1 week ,3 days. im this program #ignore leap years.


n=int(input("Enter num of days: "))
y=n//365
s=n%365
w=s//7
d=s%7

print(y,"years",w,"weeks",d,"days")

