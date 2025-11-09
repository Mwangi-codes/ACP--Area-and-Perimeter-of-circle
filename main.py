import math
class Circle():
    def __init__(self, radius):
        self.radius = radius
        
    def area(self):
        return math.pi*self.radius*self.radius
        
    def perimeter(self):
        return math.pi*2*self.radius
        
radius = int(input("Enter the radius to the circle: "))
circle = Circle(radius)
print("Area is: {:.0f} units".format(circle.area()))
print("Perimeter is: {:.0f} units".format(circle.perimeter()))