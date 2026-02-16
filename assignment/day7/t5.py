'''5. Write a program in python to take a decimal number as input and convert it into binary, octal and hexa-decimal equivalent.'''


class Num:
 def binary(self,a):
  print("Binary Equivalent:",bin(a))
 def octal(self,a):
  print("Octal Equivalent:",oct(a))
 def hexa_decimal(self,a):
  print("Hexa-decimal:",hex(a))

n=Num()
x=int(input("Enter decimal value:"))
n.binary(x)
n.octal(x)
n.hexa_decimal(x)


  
  
   

 