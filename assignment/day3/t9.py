#9. Write a python program to create a module named tempconv. In tempconv module 
#create two function ctof() and ftoc(). ctof() function converts temperature from 
#centigrade to Fahrenheit  and ftoc() function converts temperature from Fahrenheit 
#to centigrade. Now import tempconv module and test ctof() and ftoc() functions.


import tempconv

t=float(input("Enter value:"))

ctf=tempconv.ctof(t)
print("centigrade to farenheit of",t,"is",ctf)

ftc=tempconv.ftoc(t)
print("Farenheit to Centigrade of",t,"is",ftc)