#function to count even and odd numbers in list.
def count_even_odd(list):
	even=0
	odd=0
	for i in list:
		if i%2==0:
			even=even+1
		else:
			odd=odd+1
	print("Odd=",odd)
	print("Even=",even)
	
count_even_odd([10,4,5,7,8,10])