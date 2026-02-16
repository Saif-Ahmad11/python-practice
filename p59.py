#multiple inheritance
class A:
    def m1(self):
        print("m1 function of class A")
class B:
    def m2(self):
        print("m2 function of class B")
class C(A,B):
    def m3(self):
        print("m3 function of class C")

c=C()
c.m1()
c.m2()
c.m3()        

