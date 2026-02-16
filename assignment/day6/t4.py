'''4. In program (3) create a class Loan before the code of Payslip class. In Loan class 
create a method setLoan() which is used to initialize amt variable. Now inherit Loan 
class in Payslip class and in netSalary() method also print salary on hand as 
(bs+hra+da-amt). This is an example of hybrid inheritance. '''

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

class Loan:
 def setLoan(self,amt):
  self.amt=amt
  

class payslip(Loan,payrol):
 def setpayslip(self):
  print("\n*****PAY SLIP*****")
 def getpayslip(self):
  print("Net Salary:",self.bs+self.hra+self.da)
  print("Salary on hand:",self.bs+self.hra+self.da-self.amt)


id=int(input("Enter emp id:"))
name=input("Enter emp name:")
bs=eval(input("Enter basic salary:"))
hra=eval(input("Enter hra :"))
da=eval(input("Enter da:"))
l=int(input("Enter loan:"))

r=payslip()
r.setpayslip()
r.setemployee(id,name)
r.getemployee()
r.setsalary(bs,hra,da)
r.getsalary()
r.setLoan(l)
r.getpayslip()

