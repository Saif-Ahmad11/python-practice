'''5. Write a python program to create a class with name ‘Bank’. In Bank class take three 
instance variables acno, name and balance. Create a parameterized constructor to 
initialize instance variables. Now create following methods in Bank class:- 
i. deposit() – This method is used to deposit() money in account. 
ii. withdraw() – This method is used to withdraw money from account after 
checking balance. 
iii. enquiry():- This method provide balance enquiry. '''


class Bank:
 def __init__(self,acno,name,balance):
  self.acno=acno
  self.name=name
  self.balance=balance

 def deposit(self, amount):
  self.balance=self.balance+amount
  print(amount,"amount diposited,New Balance:",self.balance)
  
 def withdraw(self,amount):
  if self.balance>amount:
   self.balance=self.balance-amount
   print(amount,"amount withdraw,New Balance:",self.balance)
  else:
   print("Insufficient Balance")

 def enquiry(self):
  print("Current Balance:",self.balance)

ac=int(input("Enter account number:"))
na=input("Enter name:")
bal=float(input("Enter balance:"))

b=Bank(ac,na,bal)
b.deposit(866)
b.withdraw(6)
b.enquiry()



  
  
  
 
  