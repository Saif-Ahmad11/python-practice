'''3. Write a program in python to find division of two numbers. Also handle ValueError and ZeroDivisionError in same program. '''

try:
 a=int(input("Enter first number:"))
 b=int(input("Enter second number:"))
 c=a/b
 print("Result:",c)
except ValueError:
 print("Enter numbers only")
except ZeroDivisionError:
 print("Are you trying to divide by zero?")
finally:
 print("This is finally blocks")