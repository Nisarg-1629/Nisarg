import uuid
import math
import random
import datetime

import datetime_module
import math_module
import random_module

from mypackage import file_ops
from mypackage import unit_tools


while True:
    print("\n==============================")
    print("Welcome to Multi-Utility Toolkit")
    print("==============================")

    print("1. Date and Time Operations")
    print("2. Mathematical Operations")
    print("3. Random Data Generation")
    print("4. Generate Unique Identifier (UUID)")
    print("5. File Operations")
    print("6. Unit Conversion")
    print("7. Explore Module Attributes (dir)")
    print("8. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        datetime_module.datetime_menu()

    elif ch == 2:
        math_module.math_menu()

    elif ch == 3:
        random_module.random_menu()

    elif ch == 4:
        print("Generated UUID:", uuid.uuid4())

    elif ch == 5:
        file_ops.file_menu()

    elif ch == 6:
        unit_tools.unit_menu()

    elif ch == 7:
        print("\nAvailable Modules:")
        print("1. math")
        print("2. random")
        print("3. datetime")
        print("4. uuid")

        name = input("Enter module name: ")

        if name == "math":
            print(dir(math))

        elif name == "random":
            print(dir(random))

        elif name == "datetime":
            print(dir(datetime))

        elif name == "uuid":
            print(dir(uuid))

        else:
            print("Module Not Found")

    elif ch == 8:
        print("Thank you for using Multi-Utility Toolkit!")
        break

    else:
        print("Invalid Choice")
