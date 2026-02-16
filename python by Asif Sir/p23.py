# Single Level Inheitance

class Parent():
    def sayhello(self):
        print("hello, Everyone")
class Child(Parent):
    def saygoodbye(self):
        print("Good Bye")
c=Child()
c.saygoodbye()
c.sayhello()
