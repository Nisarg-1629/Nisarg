import random
import string

def random_menu():
    while True:
        print("\nRandom Data Generation")
        print("1. Random Number")
        print("2. Random List")
        print("3. Random Password")
        print("4. Random OTP")
        print("5. Random Sampling")
        print("6. Dice Game")
        print("7. Back to Main Menu")

        ch = int(input("Enter choice: "))

        if ch == 1:
            print("Random Number:", random.randint(1, 100))

        elif ch == 2:
            numbers = []

            for i in range(5):
                numbers.append(random.randint(1, 100))

            print("Random List:", numbers)

        elif ch == 3:
            length = int(input("Enter password length: "))

            characters = string.ascii_letters + string.digits + "@#$"
            password = ""

            for i in range(length):
                password += random.choice(characters)

            print("Password:", password)

        elif ch == 4:
            otp = ""

            for i in range(6):
                otp += str(random.randint(0, 9))

            print("Your OTP:", otp)

        elif ch == 5:
            data = [10, 20, 30, 40, 50, 60, 70]
            print("Random Sample:", random.sample(data, 3))

        elif ch == 6:
            print("Dice Number:", random.randint(1, 6))

        elif ch == 7:
            break

        else:
            print("Invalid Choice")
