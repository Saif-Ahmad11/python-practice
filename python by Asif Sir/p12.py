# Join  function

lst=["Riya", "John", "Bob", "Alice"]

for l in lst:
    print(l, end=",")            # it gives comma every words

s=",".join(lst)                   # it does not gives comma in last word
print(type(s))
print(s)


#polindrome

name=input("Enter sentence:")
print("".join(reversed(name)))
print(name[::-1])