#WAPP to function to check even or odd

def check(a):
	if a%2==0:
		return("even")
	else:
		return("odd")

num=int(input("Enter a number:"))
oddeven=check(num)
print(oddeven)