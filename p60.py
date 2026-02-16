#Hibrid inheritance

class A:
    def m1(self):
        print("m1 is function of class A")
class B(A):
    def m2(self):
        print("m2 is function of class B")
class C(A):
    def m3(self):
        print("m3 is function of class C")

class D(C):
    def m3(self):
        print("m3 is function of class C")

d=D()
d.m3()

c=C()
c.m1()
c.m3()

b=B()
b.m1()
b.m2()