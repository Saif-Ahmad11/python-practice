'''4. In program (3) create a class Loan before the code of Payslip class. In Loan class 
create a method setLoan() which is used to initialize amt variable. Now inherit Loan 
class in Payslip class and in netSalary() method also print salary on hand as 
(bs+hra+da-amt). This is an example of hybrid inheritance. '''



class Employee:
    def setEmployee(self,empid,empname):
        self.empid=empid
        self.empname=empname
    def getEmployee(self):
        print("Employee id",self.empid)
        print("Employee Name",self.empname)
class Payroll(Employee):
    def setpayroll(self,bs,hra,da):
        self.bs=bs
        self.hra=hra
        self.da=da
    def getpayroll(self):
        print("HRA =",self.hra)
        print("BS =",self.bs)
        print("HRA =",self.da)

class Loan:
    def setLoad(self,amt):
        self.amt=amt




class Payslip(Payroll):
    def netSalary(self):
        print("Net Salary =",self.hra + self.da + self.bs)                    

empid=int(input("Enter Employee id:"))
empname=input("Enter Employee name:")
hra=int(input("Enter hra:"))
bs=int(input("Enter bs:"))
da=int(input("Enter da:"))

ps=Payslip()
ps.setEmployee(id,empname)
ps.getEmployee()
ps.setpayroll(hra,bs,da)
ps.getpayroll()
ps.netSalary()
