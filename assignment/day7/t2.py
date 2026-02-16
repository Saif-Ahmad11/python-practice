'''2. Write a program in python to create a class with name Bank. In Bank class create a method interest() which return 0 value. Now override interest method in class Sbi and Pnb. '''

class Bank:
 def interest(self):
  return 0
class Sbi(Bank):
 #def interest(self):
  print("This is class SBI override Bank class")
class Pnb(Bank):
 #def interest(self):
  print("This is class PNB override Bank class")
 
b=Bank()
b.interest()
 
#s=Sbi()
b.interest()

#p=Pnb()
b.interest()