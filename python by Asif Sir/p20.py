""" Constructer--

1. Constructer is a special type of method, which is called by itself as we create an object of any class.
2. In python constructer is "__init()"
3. It helps in object memory allocation.

types of constructer
1. 
"""

class Human():
    def __init__(self,name):
        print(name,"Object Created")
    scientific_name = "Homo Sepciens"
    def think(self):
        print("Thinkingg......")
    def talk(self):
        print("Talking......")
suyash =Human("Suyash Sri..")
print(suyash.scientific_name)
suyash.think()            
suyash.talk()            