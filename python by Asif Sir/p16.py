#anagram checking

str1=(input("Enter first string:").lower()).strip()
str2=(input("Enter second string:").lower()).strip()
s1=sorted(str1)                                          #reverse=True 
print(s1)
s2=sorted(str2)
print(s2)

if s1==s2:
    print("Anagram")
else:
    print("Not Anagram")    



# 2nd method

str1=list((input("Enter first string:").lower()).strip())
str2=list((input("Enter second string:").lower()).strip())

if str==str2:
    print("Anagram")
else:
    print("Not Anagram")    