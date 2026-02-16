# Ecapsulation
# In python, encapsulation is a way to restrict access to certain componenets of an object yo prevent the accidentql modification of data.
#Wrapping of data in a single unit is called encapsulation.


class car():
    def __init__(self,name,model,color):
        self.name=name
        self.model=model
        self.color=color
    def display(self):
        print(f"""Car Name =={self.name}
Model = {self.model}
Color = {self.color}
""")

scorpio = car("Mahindra Scorpio","N- 2025", "Z-black")
scorpio.display()

bmw= car("BMW","Sefender","Blue")
bmw.display()