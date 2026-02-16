#Dcitionary

# d={}
# for i in range(5):
#     key=input("Enter key:")
#     val=input("Enter value:")
#    # d.update({key:val})
#     d[key]=val
# print(d)    

# removing item in dict
stu={
    '1002': 98,
    '1003': "Cat",
    '1004': 76.4
}
print(stu)
del stu['1004']    # remove only one key-pair
print(stu)
stu.clear()       # remove all key-pairs
print(stu)