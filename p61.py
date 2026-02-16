class Base:
    def showBase(self):
        print("this message from base class")
class Derived(Base):
    def showDerived(self):
        print("This message from derived class")  

D=Derived()
D.showDerived()
D.showBase()