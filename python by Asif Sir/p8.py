# String
#Set of chaacters, Immutable, Indexed

name ="Saif ahmad"
print(type(name))
name="Virat Kohli"

#slicing
length=len(name)
print(name[:])
print(name)


#multiline String
poem= """ twinkle twinkle, little star
 How i wonder what uou are"""
print(poem)


#Iteration in String
player="Virat Kohli"
for c in player:
    print(c)


#reverse String
rev=""
for c in player:
    rev=c+rev
print(rev)  

print(player[::-1])

