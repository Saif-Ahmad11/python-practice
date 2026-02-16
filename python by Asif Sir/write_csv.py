import csv

data=[
    ['Name','Course','Year'],
    ['Mohd. Asif','CSE','Final'],
    ['Atul Sharma','IT','Final'],
    ['Sruti Srivastwa','CSE','Final'],
    ['Farooq','BCA','1st']
]
file=open("new_data.csv","w", newline="")
w= csv.writer(file)
w.writerows(data)


#reading data
# file.seek(0)
# f=open("new_data.csv", "r")
# data=csv.reader(f)
# for r in data:
#     print(r)
# f.close() 

#reading 
file.seek(0)
file=open("new_data.csv", "r")
#loaded_data =csv.reader(file)
loaded_data = csv.DictReader(file)
for row in loaded_data:
    print(row)
file.close()    