class Rectangle():
    def __init__(self,l,w):
        self.length = l
        self.width = w
    def Rectangle_area(self):
        return self.length*self.width
    
ob1 = Rectangle(12,10)
print("area = ",ob1.Rectangle_area())
