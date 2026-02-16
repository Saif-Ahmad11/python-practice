'''4. Write a python program to create a class with name ‘Student’. In Student class take 
three instance variables rollno, name and fee. Now create a parameterized 
constructor to initialize variables and create a method display() which display values 
of instance variables. Test the class ‘Student’. '''

class Student:
 def __init__(self,rollno,name,fee):
  self.rollno=rollno
  self.name=name
  self.fee=fee
  print("Your data is Here")

 def display(self):
  print("Student rollno:",self.rollno)
  print("Student name:",self.name)
  print("Student fee:",self.fee)

r=int(input("Enter roollno:"))
n=input("Enter name:")
f=int(input("Enter fee:"))

st=Student(r,n,f)
st.display()
  