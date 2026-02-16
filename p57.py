# multilevel Inheritence
class A:
    def rohan(self):
        print("Rohan")
class B(A):
    def mohan(self):
        print("Mohan")
class C(B):
    def sohan(self):
        print("Sohan")

s=C()
s.rohan()        
s.mohan()        
s.sohan()        