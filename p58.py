#Hierachical Inheritance 
class A:
    def m1(self):
        print("m1 is function of class A")
class B(A):
    def m2(self):
        print("m2 is function of class B")
class C(A):
    def m3(self):
        print("m3 is function of class C")

f_b=B()
f_c=C()

f_b.m1()
f_b.m2()
f_c.m1()
f_c.m3()
