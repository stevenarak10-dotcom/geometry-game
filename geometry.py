import math


class Point:

  def __init__(self, x, y):
    self.x = x
    self.y = y

  def falls_in_rectangle(self, lowleft, upright):  
    """Checks if the point is strictly inside the rectangle."""
    if lowleft.x < self.x < upright.x and lowleft.y < self.y < upright.y:
      return True
    else:
      return False

  def distance(self, x, y):
    """Calculates the distance to another point given its (x, y) coordinates."""
    return math.sqrt((x - self.x) ** 2 + (y - self.y) ** 2)

  def distance_from_point(self, point):
    """Calculates the distance to another Point object using distance()."""
    return self.distance(point.x, point.y)


class Rectangle:

  def __init__(self, lowleft_point, upright_point):
    self.lowleft = lowleft_point
    self.upright = upright_point

  def area(self):
    """Calculates the area of the rectangle."""
    width = self.upright.x - self.lowleft.x
    height = self.upright.y - self.lowleft.y
    return width * height

p = Point(4, 5)
print(p.falls_in_rectangle(Point(2, 2), Point(8, 7)))  # Output: True
print(p.falls_in_rectangle(Point(5, 5), Point(8, 7)))  # Output: False

rect = Rectangle(Point(2, 2), Point(8, 7))
print(rect.area())  # Output: 30