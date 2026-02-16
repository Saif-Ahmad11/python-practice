#WAP funtion to count vowels in string.

def cv(s):
	vowels="aeiouAEIOU"
	count=0
	for ch in s:
		if ch in vowels:
			count =count+1
	return(count)
print(cv("Education"))	
