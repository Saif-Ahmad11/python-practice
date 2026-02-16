# super()  functiom

class Parent:
    def __init__(self):
        print("Parent Constructer")
class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child Constructer")        

obj=Child()
