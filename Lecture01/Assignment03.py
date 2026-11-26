#Write a program that asks the user for the radius of a circle and then prints out the
# area with two decimals of the circle.

length = float(input("Enter the length of rectangle: "))
width = float(input("Enter the width of the rectangle: "))

perimeter = 2 * (length + width)
area = length * width

print(f"Perimeter: {perimeter}")
print(f"Area: {area}")
