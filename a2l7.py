class Parrot:
    species = "bird"
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def sing(self,song):
        return "{} sing {}". format(self.name,song)
    
    def dance(self):
        return "{} is dancing ". format(self.name)
    
oreo = Parrot("oreo",4)

print(oreo.sing("happy"))
print(oreo.dance())
