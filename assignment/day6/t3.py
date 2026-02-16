'''3. Write a python program to create a class Employee. In Employee class take two 
instance variables empid and empname. In Employee class create two methods 
setEmployee() and getEmployee(). setEmployee() method is used to initialize 
instance variables empid and empname whereas getEmployee() method is used to 
display values of empid and empname. By inheriting Employee class create a new 
class Payroll. In Payroll class create three instance variables bs, hra and da. In Payroll 
class create two methods setPayroll() and getPayroll(). setPayroll() method is used to 
initialize variables bs, hra and da whereas getPayroll() method is used to display 
values of bs, hra and da. Now by inheriting Payroll class create a new class Payslip. In 
Payslip class create a method named netSalary() which displays net salary with 
addition of basic salary, hra and da. Now test Payslip class. This is an example of 
multilevel inheritance. '''


class employee:
 def setemployee(self,id,name):
  self.empid=id
  self.empname=name
 def getemployee(self):
  print("Employee id",self.empid)
  print("Employee name",self.empname)

class payrol(employee):
 def setsalary(self,bs,hra,da):
  self.bs=bs
  self.hra=hra
  self.da=da
 def getsalary(self):
  print("Basic Salary:",self.bs)
  print("House Rent allownces:",self.hra)
  print("Dearest allownces:",self.da)

class payslip(payrol):
 def setpayslip(self):
  print("\n*****PAY SLIP*****")
 def getpayslip(self):
  print("Net Salary:",self.bs+self.hra+self.da)


id=int(input("Enter emp id:"))
name=input("Enter emp name:")
bs=eval(input("Enter basic salary:"))
hra=eval(input("Enter hra :"))
da=eval(input("Enter da:"))

r=payslip()
r.setpayslip()
r.setemployee(id,name)
r.getemployee()
r.setsalary(bs,hra,da)
r.getsalary()
r.getpayslip()
