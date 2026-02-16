'''Write a python program to create a class with name ‘Rectangle’. In ‘Rectangle’ class 
take two instance variables length and breadth. Now create a parameterized 
constructor to initialize variables and create a method area() which return area of 
rectangle. Test the class ‘Rectangle’. '''

class Ractangle:
 def __init__(self,length,breadth):
  self.length=length
  self.breadth=breadth
 
 def area(self):
  print("Area of ractange:",self.length*self.breadth)

len= int(input("Enter length:"))
ben = int(input("Enter breadth:"))
t=Ractangle(len,ben)

t.area()


