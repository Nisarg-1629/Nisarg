def file_menu():
    while True:
        print("\nFile Operations")
        print("1. Create File")
        print("2. Write to File")
        print("3. Read File")
        print("4. Append to File")
        print("5. Back to Main Menu")

        ch = int(input("Enter choice: "))

        if ch == 1:
            name = input("Enter file name: ")

            f = open(name, "w")
            f.close()

            print("File Created Successfully")

        elif ch == 2:
            name = input("Enter file name: ")
            data = input("Enter data: ")

            f = open(name, "w")
            f.write(data)
            f.close()

            print("Data Written Successfully")

        elif ch == 3:
            name = input("Enter file name: ")

            try:
                f = open(name, "r")
                print("File Content:")
                print(f.read())
                f.close()

            except FileNotFoundError:
                print("File Not Found")

        elif ch == 4:
            name = input("Enter file name: ")
            data = input("Enter data: ")

            f = open(name, "a")
            f.write("\n" + data)
            f.close()

            print("Data Added Successfully")

        elif ch == 5:
            break

        else:
            print("Invalid Choice")
