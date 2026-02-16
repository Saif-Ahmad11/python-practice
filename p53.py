class Student:
    def __init__(self,rollno, name,fee):
        self.rollno=rollno
        self.name=name
        self.fee=fee
    def display(self):
        print("Roll No =",self.rollno)
        print("NAme =",self.name)
        print("Fee =",self.fee)

roll=int(input("Enter rollno="))        
name=input("Enter name=")
fee=int(input("Enter fee="))   

s=Student(roll,name,fee)
s.display()