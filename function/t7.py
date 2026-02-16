#Write a python program to take number of days as input now display years, weeks 
#and days. E.g. If user input 375 days then output will be 1 years, 1 weeks and 3 days. 
#In this program ignore leap year. 

def count(n):
 y=n//365
 s=n%365
 w=s//7
 d=s%7
 print(y,"Year",w,"Week",d,"Days")

n=int(input("enter num of days:"))
result=count(n)


