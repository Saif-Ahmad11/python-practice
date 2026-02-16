#String

name="Gautam gambhir"
print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())      #first word Capital


str1="a"
str2="A"
if str1.lower()==str2.lower():
    print("Equal")
else:
    print("Not Equal")    

#finding ASCII value for charecter
print(chr(65))   
#finding charecter value form ASCII
print(ord("C"))

print(str1.isdigit())
print(str1.isnumeric())