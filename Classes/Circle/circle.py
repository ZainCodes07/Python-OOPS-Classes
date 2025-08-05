class Circle:
    def __init__(self, radius, x, y):
        self.radius = radius
        self.circumference = 2*3.142*radius*radius
        self.area = 3.142*radius*radius
        self.x = x
        self.y = y

    def set(self, radius, x, y):
        self.radius = radius
        self.circumference = 2*3.142*radius*radius
        self.area = 3.142*radius*radius
        self.x = x
        self.y = y

    def get(self):
        return self.radius, self.circumference, self.area, self.x, self.y

    def show(self):
        print("Circumference of circle:", self.circumference)
        print("Area of circle:", self.area)
        print("Radius of circle:", self.radius)
        print("Center coordinates: (", self.x, ",", self.y, ")")
