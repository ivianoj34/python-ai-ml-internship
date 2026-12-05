
import math


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius


class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth


class Triangle:
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


while True:
    print("\n--- SHAPES MENU ---")
    print("1. Circle")
    print("2. Rectangle")
    print("3. Triangle")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        radius = float(input("Enter radius: "))
        if radius > 0:
            shape = Circle(radius)
            print("Area of Circle:", round(shape.area(), 2))
        else:
            print("Enter a positive value!")

    elif choice == "2":
        length = float(input("Enter length: "))
        breadth = float(input("Enter breadth: "))

        if length > 0 and breadth > 0:
            shape = Rectangle(length, breadth)
            print("Area of Rectangle:", shape.area())
        else:
            print("Enter positive values!")

    elif choice == "3":
        base = float(input("Enter base: "))
        height = float(input("Enter height: "))

        if base > 0 and height > 0:
            shape = Triangle(base, height)
            print("Area of Triangle:", shape.area())
        else:
            print("Enter positive values!")

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
