import json

data = {
"empid" : "SPI- 2140",
"empname" : "Mo. Asif",
"designation" : "Software Engineer",
"department" : "IT",
"Age" : 28
}

file = open("emp.json", "w+")
json.dump(data,file,indent=4)
print("Data Adeed")

file.seek(0)
data = json.load(file)
print(data)
file.close()