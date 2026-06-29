# First, define the class
import math

class Circle:
    total_count = 0

    def __init__(self, radius: float, color: str):
        self.radius = radius
        self.color = color
        Circle.total_count += 1

    def get_radius(self) -> float:
        return self.radius

    def get_diameter(self) -> float:
        return 2 * self.radius

    def calculate_area(self) -> float:
        return math.pi * (self.radius ** 2)

    def calculate_circumference(self) -> float:
        return 2 * math.pi * self.radius

    def get_color(self) -> str:
        return self.color

    def set_color(self, new_color: str):
        self.color = new_color

    @classmethod
    def get_circle_total_count(cls) -> int:
        return cls.total_count

# Now create instances
circle1 = Circle(5.0, "Red")
circle2 = Circle(7.0, "Blue")
circle3 = Circle(3.0, "Green")

print("Total Circles Created:", Circle.get_circle_total_count())
print("Circle 1")
print("Radius: ", circle1.get_radius())
print("Diameter: ", circle1.get_diameter())
print("Area: ", circle1.calculate_area())
print("Circumference: ", circle1.calculate_circumference())
print("Color: ", circle1.get_color())

print("\nCircle 2")
print("Radius: ", circle2.get_radius())
print("Diameter: ", circle2.get_diameter())
print("Area: ", circle2.calculate_area())
print("Circumference: ", circle2.calculate_circumference())
print("Color: ", circle2.get_color())

print("\nCircle 3")
print("Radius: ", circle3.get_radius())
print("Diameter: ", circle3.get_diameter())
print("Area: ", circle3.calculate_area())
print("Circumference: ", circle3.calculate_circumference())
print("Color: ", circle3.get_color())
circle3.set_color("Yellow")
print("New Color:", circle3.get_color())