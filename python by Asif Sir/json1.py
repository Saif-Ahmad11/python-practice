import json

file=open('n.json','r')
data = json.load(file)
print(data['users'][0])

# user1=data['user'][0]
# for k,v in user1.items:
#     print(f"{k}={v}")
#     if k=="address":
#         for k1,v1 in user['address'].items():
file.close()