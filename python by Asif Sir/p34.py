# Iterator

# lst=[1,2,3,4,5,6,7]
# print(lst[6])

# it=iter(lst)
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))


# Genarator
def simple_generator(n):
    for i in range(n):
        yield i
gen=simple_generator(10)
print(next(gen))        
print(next(gen))        
print(next(gen)) 

s=0
for i in gen:
    s=s+i
print(s)    