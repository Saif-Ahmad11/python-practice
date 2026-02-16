# Super()  function

class A:
    def Add(self,a,b):
        return a-b
class B(A):
    def Add(self,a,b):
        print(super().Add(a,b))      
        return a+b

a=int(input("Enter a:"))
b=int(input("Enter b:"))
obj=B()
print(obj.Add(a,b))
   

