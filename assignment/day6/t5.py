#5. Write a python program to demonstrate super keyword. 

class parent:
 def atb(self):
  print("This is parent class method")
class child(parent):
 def atb2(self):
  super().atb()
  print("This is child class method")

c=child()
c.atb2()