class parrot:
    species = "bird"

    def __init__(self,name,age):
        self.name = name
        self.age = age
    
oreo = parrot("oreo",4)
woo = parrot("woo",10)

print("oreo is a ", oreo.species)
print (oreo.name)

print("woo is a ", woo.species)
print (woo.name)

print(woo.age)
