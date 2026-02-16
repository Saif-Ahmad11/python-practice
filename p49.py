#set and get values with non-static variables.


class Employee:                                    #class
    def setvalue(self,empid,empname,empsal):       #function
        self.empid=empid                           #non-static variables
        self.empname=empname
        self.empsal=empsal

    def getvalue(self):                           #function
        print("Employee Id =",self.empid)    
        print("Employee Name =",self.empname)    
        print("Employee Salary =",self.empsal)    
e=Employee()
id=int(input("Enter Id :"))
name=input("Enter Name :")
sal=int(input("Enter Salary :"))
e.setvalue(id,name,sal)
e.getvalue()        