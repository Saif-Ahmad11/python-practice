#finding a word in string and replace

str=input("Enter String:")
fw=input("Enter word to find:")
rw=input("Enter word to replace:")

r=str.replace(fw,rw)
print("Original String=",str)
print("Replaced String=",r)