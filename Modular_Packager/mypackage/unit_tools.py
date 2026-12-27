def unit_menu():
    while True:
        print("\nUnit Conversion")
        print("1. Kilometer to Meter")
        print("2. Meter to Kilometer")
        print("3. Celsius to Fahrenheit")
        print("4. Back to Main Menu")

        ch = int(input("Enter choice: "))

        if ch == 1:
            km = float(input("Enter kilometer: "))
            print("Meters:", km * 1000)

        elif ch == 2:
            m = float(input("Enter meters: "))
            print("Kilometers:", m / 1000)

        elif ch == 3:
            c = float(input("Enter Celsius: "))
            f = (c * 9/5) + 32
            print("Fahrenheit:", f)

        elif ch == 4:
            break

        else:
            print("Invalid Choice")
