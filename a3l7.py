lass CSSstudent:
    stream = "cse"
    def __init__(self,roll):
        self.roll = roll

    def setAddress(self,address):
      self.address = address

    def getAddress(self):
       return self.address
    
add = CSSstudent(101)
add.setAddress("Pune,Maharashtra")
print(add.getAddress())

a = CSSstudent(101)
b = CSSstudent(102)
print (a.address)
print (a.roll)
