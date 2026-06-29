class Polygon:

    def __init__(self, name, num.sides):
        self.name = name
        self.num_sides = num.sides
    def __str__(self):
        print(f"A polygon with {self.num_sides} is called a {self.name}")

class Triangle(Polygon):
    def __init__(self):
        super().__init__(3)
    def __str__(self):
        return f"A triangle (3 sides)"

class Equilateral(Triangle):
    def __str__(self):
        return f"An equilateral triangle (3 equal sides)"
class Scalene(Triangle):
    def __str__(self):
        return f"A scalene triangle (no equal sides)"
class Isosceles(Triangle):
    def __str__(self):
        return f"An isosceles triangle (2 equal sides)"
class RightTriangle(Triangle):
    def __str__(self):
        return f"A right triangle (angle = 90 degrees)"
class ObtuseTriangle(Triangle):
    def __str__(self):
        return f"An obtuse triangle (angle > 90 degrees)"
class AcuteAngle(Triangle):
    def __str__(self):
        return f"An obtuse triangle (angle < 90 degrees)"

class Pentagon(Polygon):
    def __init__(self):
        super().__init__(5)
    def __str__(self):
        return f"A pentagon (5 sides)"

class Hexagon(Polygon):
    def __init__(self):
        super().__init__(6)
    def __str__(self):
        return f"A hexagon (6 sides)"

class Quadrilateral(Polygon):
    def __init__(self):
        super().__init__(4)
    def __str__(self):
        return f"A quadrilateral (4 sides)"
class Trapezoid(Quadrilateral):
    def __str__(self):
        return f"A trapezoid (2 parallel sides)"
class Isosceles_Trapezoid(Quadrilateral):
    def __str__(self):
        return f"A trapezoid (2 parallel sides)"
class Parallelogram(Quadrilateral):
    def __str__(self):
        return f"A parallelogram (2 pairs of parallel sides)"
class Rectangle(Quadrilateral):
    def __str__(self):
        return f"A rectangle (2 pairs parallel sides)"
class Rhombus(Quadrilateral):
    def __str__(self):
        return f"A rhombus (4 parallel sides)"
class Square(Quadrilateral):
    def __str__(self):
        return f"A square (4 parallel sides)"
class Kite(Quadrilateral):
    def __str__(self):
        return f"A kite (no parallel sides)"

