# Variables n class

class Employees():
    company = "Softpro Group of Companies"
    def setvalue(self,id,name,age):
        self.id=id
        self.name=name
        self.age=age
    def display(self):
        print("COMPANY :",self.company)
        print("ID :",self.id)    
        print("NAME :",self.name)    
        print("AGE :",self.age)    
    
manish= Employees()
print(manish.company) 
manish.setvalue("SPI- 2023","Manish Yadav", 23)
manish.display()   

asif= Employees()
print(asif.company)
asif.company 
asif.setvalue("SPI- 2024","Manish Yadav", 22) 
asif.display()

mohit = Employees()
print(mohit.company)
mohit.setvalue("SPI-2025","Mohit Sharma", 23)
mohit.display()