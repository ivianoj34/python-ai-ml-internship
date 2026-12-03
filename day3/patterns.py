
def multiplication_table():
    n = int(input("Enter a number: "))

    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")


def right_angle_pattern():
    n = int(input("Enter number of rows: "))

    for i in range(1, n + 1):
        print("* " * i)


def pyramid_pattern():
    n = int(input("Enter number of rows: "))

    for i in range(1, n + 1):
        print(" " * (n - i) + "* " * i)


while True:
    print("\n----- TASK 1 MENU -----")
    print("1. Multiplication Table")
    print("2. Right Angle Star Pattern")
    print("3. Pyramid Star Pattern")
    print("0. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        multiplication_table()

    elif choice == 2:
        right_angle_pattern()

    elif choice == 3:
        pyramid_pattern()

    elif choice == 0:
        print("Exiting Task 1")
        break

    else:
        print("Invalid choice")
