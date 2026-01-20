print("================== \
Area Calculator 📐 \
================== \
1) Triangle \
2) Rectangle \
3) Square \
4) Circle \
5) Quit")

shape = int(input("Choose a shape (1-5): "))
if shape ==1:
    base = float(input("Enter the base of the triangle: "))
    height = float(input("Enter the height of the triangle: "))
    area = 0.5 * base * height
    print(f"The area of the triangle is {area}")

elif shape ==2:
    length = float(input("Enter the length of the rectangle: "))
    width = float(input("Enter the width of the rectangle: "))
    area = length * width
    print(f"The area of the rectangle is {area}")

elif shape ==3:
    side = float(input("Enter the side of the square: "))
    area = side * side
    print(f"The area of the square is {area}")

elif shape ==4:
    radius = float(input("Enter the radius of the circle: "))
    area = 3.14159 * radius * radius
    print(f"The area of the circle is {area}")

else:
    print("Goodbye!")
    exit()
