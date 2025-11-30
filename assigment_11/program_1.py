import math 

class Shape:
    def __init__(self):
        pass # no other attributes need to be made so I passed 

class Rectangle(Shape):
    def __init__(self, width, height):
        Shape.__init__(self)

        # specfic properties 
        self.width = width 
        self.height = height 

    def get_area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        Shape.__init__(self)

        # specfic properties 
        self.radius = radius

    def get_area(self):
        return math.pi * self.radius ** 2


def main():

    # list of diffrent shape objects 
    shapes = [Rectangle(6,7), Circle(16), Rectangle(8,8), Circle(1.5)]

    print("Area of various shapes: ")

    for shape in shapes:

        area = shape.get_area()

        if isinstance(shape, Rectangle):
            print(f"Rectangle area: {area:.2f}")

        elif isinstance(shape, Circle):
            print(f"Circle area: {area:.2f}")

if __name__ == "__main__":
    main()


        
    
