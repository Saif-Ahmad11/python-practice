#Sum of natural number

def sum(n):
    if n==0:
        return 0
    return n+sum(n-1)
num=int(input("Enter no:"))
print("Sum ",sum(num))