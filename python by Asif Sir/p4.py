# traversal in dictionary
# list= [1,44,69]

dict1={
    '1001': 22,
    '1002': 23
}

# for k in dict1:
#     print(k)

# for k in dict1.values():     #value  (in form of tuple)
#     print(k) 
# for k in dict1.keys():      #keys
#     print(k)    
# for k in dict1.items():     #items
#     print(k)     
# for k,v in dict1.items():     
#     print(k,v)     

# addimg key in dict
dict1['1008']=22  
dict1.update({'1004': 25,'1005':38})  
# print(dict1)

# getting element
print(dict1['1003'])       
print(dict1.get('1010'))   # it does not give key error, gives none 




