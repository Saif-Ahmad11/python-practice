#2. Write a python program to create a class with name ‘Employee’. In Employee class 
#take three instance variables empid, empname and salary. Create two methods in 
#Employee class first setEmployee() and second display(). setEmployee() method 
#initialize instance variables empid, empname, salary and display() method display 
#value of empid, empname and salary. Now test Employee class. 

class Employee:
  def setemployee(self,empid,empname,salary):
   self.empid=empid
   self.empname=empname
   self.salary=salary

 
  def display(self):
   print("Emp id:",self.empid)
   print("Emp name:",self.empname)
   print("Emp salary:",self.salary)

id=int(input("Enter id:"))
name=input("Enter name:")
salary=int(input("Enter salary:"))

s=Employee()
s.setemployee(id,name,salary)
s.display()