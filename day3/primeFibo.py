
def prime_numbers():
    n = int(input("Enter the limit N: "))

    print("Prime numbers up to", n, ":")

    for num in range(2, n + 1):
        prime = True

        for i in range(2, num):
            if num % i == 0:
                prime = False
                break

        if prime:
            print(num, end=" ")

    print()


def fibonacci_series():
    n = int(input("Enter number of terms: "))

    a = 0
    b = 1

    print("First", n, "Fibonacci numbers:")

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

    print()


while True:
    print("\n----- TASK 2 MENU -----")
    print("1. Prime Numbers up to N")
    print("2. First N Fibonacci Numbers")
    print("0. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        prime_numbers()

    elif choice == 2:
        fibonacci_series()

    elif choice == 0:
        print("Exiting Task 2")
        break

    else:
        print("Invalid choice")
