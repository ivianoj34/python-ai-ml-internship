
def sieve():
    n = int(input("Enter the limit: "))

    if n < 2:
        print("No prime numbers found.")
        return

    prime = [True] * (n + 1)
    prime[0] = False
    prime[1] = False

    for i in range(2, int(n ** 0.5) + 1):
        if prime[i]:
            for j in range(i * i, n + 1, i):
                prime[j] = False

    print("Prime numbers:")
    for i in range(2, n + 1):
        if prime[i]:
            print(i, end=" ")

    print()


def fizzbuzz():
    n = int(input("Enter the limit: "))

    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)


while True:
    print("\n--- STRETCH TASK ---")
    print("1. Sieve of Eratosthenes")
    print("2. FizzBuzz")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        sieve()
    elif choice == 2:
        fizzbuzz()
    elif choice == 3:
        print("Program ended.")
        break
    else:
        print("Invalid choice.")
