#5. Write a python program to create a tuple of five numbers. Now apply len(), max(), 
#min() and sum() functions on tuple. 


num=()
print("Enter five numbers")
for i in range(5):
 n=eval(input())
 num=num+ (n,)
print("Tuple Numbers:",num)

print("length of tuple number:",len(num))
print("Maximum number:",max(num))
print("Minimum number:",min(num))
print("Sum of numbers number:",sum(num))