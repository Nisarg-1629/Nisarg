import datetime
import time

def datetime_menu():
    while True:
        print("\nDate and Time Operations")
        print("1. Current Date and Time")
        print("2. Difference Between Dates")
        print("3. Custom Date Format")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")

        ch = int(input("Enter choice: "))

        if ch == 1:
            now = datetime.datetime.now()
            print("Current Date and Time:", now)

        elif ch == 2:
            d1 = input("Enter first date (YYYY-MM-DD): ")
            d2 = input("Enter second date (YYYY-MM-DD): ")

            date1 = datetime.date.fromisoformat(d1)
            date2 = datetime.date.fromisoformat(d2)

            diff = abs((date2 - date1).days)
            print("Difference:", diff, "days")

        elif ch == 3:
            now = datetime.datetime.now()
            print(now.strftime("%d-%m-%Y %H:%M:%S"))

        elif ch == 4:
            input("Press Enter to start stopwatch")
            start = time.time()

            input("Press Enter to stop stopwatch")
            end = time.time()

            print("Time:", round(end - start, 2), "seconds")

        elif ch == 5:
            seconds = int(input("Enter seconds: "))

            while seconds > 0:
                print(seconds)
                time.sleep(1)
                seconds -= 1

            print("Time's Up!")

        elif ch == 6:
            break

        else:
            print("Invalid Choice")
