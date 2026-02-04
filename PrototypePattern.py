class Shape:
    def __init__(self, source=None):
        if source:
            self.x = source.x
            self.y = source.y
            self.color = source.color
        else:
            self.x = 0
            self.y = 0
            self.color = "black"

    def clone(self):
        print("Для копіювання")


class Rectangle(Shape):
    def __init__(self, source=None):
        super().__init__(source)
        if source:
            self.width = source.width
            self.height = source.height
        else:
            self.width = 0
            self.height = 0

    def clone(self):
        return Rectangle(self)


class Circle(Shape):
    def __init__(self, source=None):
        super().__init__(source)
        if source:
            self.radius = source.radius
        else:
            self.radius = 0

    def clone(self):
        return Circle(self)


rectangle1 = Rectangle()
rectangle1.x = 1
rectangle1.y = 2
rectangle1.color = "red"
rectangle1.width = 3
rectangle1.height = 4

rectangle2 = rectangle1.clone()
rectangle2.color = "blue"

print("rectangle1 color:", rectangle1.color)
print("rectangle1 width:", rectangle1.width)
print("rectangle2 color:", rectangle2.color)
print("rectangle2 width:", rectangle2.width)


circle1 = Circle()
circle1.x = 11
circle1.y = 22
circle1.color = "green"
circle1.radius = 33

circle2 = circle1.clone()
circle2.color = "yellow"

print("circle1 color:", circle1.color)
print("circle1 radius:", circle1.radius)
print("circle2 color:", circle2.color)
print("circle2 radius:", circle2.radius)