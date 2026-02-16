# Lambda function
# num=5
# is_even_or_odd =lambda x : "Even" if x%2==0 else "Odd"
# print(is_even_or_odd(num))


# filer() function  (print only even in list  im given list)  
# lst=[1,2,3,4,5,6,7,8]
# def is_even(num):
#     return num%2==0
# def is_odd(num):
#     return num%2==1
# even_numbers=list(filter(is_even,lst))
# odd_numbers=list(filter(is_odd,lst))
# print(even_numbers)
# print(odd_numbers)



#  map() function 
# map() used to perfornm operation on each elements of collection
def square(n):
    return n**2

l=[1,2,4,6,78,9,]

sq_numbers=list(map(square,l))
print(sq_numbers)
