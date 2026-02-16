#7. Write a python program to print table of given number in given format:- 
#2*1=2 
#2*2=4 
#2*3=6 
#. 
#. 
#2*10=20



a=int(input("Enter value: "))
for i in range(1,11):
 print(a,"*",i,"=",a*i)