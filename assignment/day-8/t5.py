# take string as input and count occurance of 'the' word

str=input("Enter your sentence:")
word=input("Enter your word you want to search:")
s=str.split()
count=0
for i in s:
    if i==word:
        count=count+1    
print(count)        
       