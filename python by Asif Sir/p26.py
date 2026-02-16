# 1

class Base():
    def showbase(self):
        print("This message from base class")
class Derived(Base):
    def showderived(self):
        print("This message from derived class")

obj= Derived()
obj.showbase()               
obj.showderived()               
