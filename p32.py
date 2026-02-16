#Exception Handling
try:
    a=int(input("Enter first Number:"))
    b=int(input("Enter second Number:"))
    div=a/b
    print("Dibision =",div)
except ValueError:
    print("Enter Ingeters Only")   
except ZeroDivisionError:
    print("Dont't divide by 0")    
finally:
    print("Come back again!")     