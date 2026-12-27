import math

def math_menu():
    while True:
        print("\nMathematical Operations")
        print("1. Factorial")
        print("2. Compound Interest")
        print("3. Trigonometry")
        print("4. Area of Shapes")
        print("5. Back to Main Menu")

        ch = int(input("Enter choice: "))

        if ch == 1:
            n = int(input("Enter number: "))
            print("Factorial:", math.factorial(n))

        elif ch == 2:
            p = float(input("Enter principal amount: "))
            r = float(input("Enter rate: "))
            t = float(input("Enter time in years: "))

            amount = p * (1 + r / 100) ** t
            ci = amount - p

            print("Compound Interest:", round(ci, 2))
            print("Total Amount:", round(amount, 2))

        elif ch == 3:
            degree = float(input("Enter angle in degrees: "))
            radian = math.radians(degree)

            print("Sin:", math.sin(radian))
            print("Cos:", math.cos(radian))
            print("Tan:", math.tan(radian))

        elif ch == 4:
            print("1. Circle")
            print("2. Rectangle")
            print("3. Triangle")

            choice = int(input("Enter choice: "))

            if choice == 1:
                r = float(input("Enter radius: "))
                print("Area:", math.pi * r * r)

            elif choice == 2:
                l = float(input("Enter length: "))
                w = float(input("Enter width: "))
                print("Area:", l * w)

            elif choice == 3:
                b = float(input("Enter base: "))
                h = float(input("Enter height: "))
                print("Area:", 0.5 * b * h)

            else:
                print("Invalid Choice")

        elif ch == 5:
            break

        else:
            print("Invalid Choice")
