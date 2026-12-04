def factorial(n):
    assert n >= 0, "Number must be non-negative"

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


def fibonacci(n):
    assert n >= 0, "Number must be non-negative"

    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)


# Factorial
num = int(input("Enter number for factorial: "))

print("Factorial:", factorial(num))

# Fibonacci
num = int(input("\nEnter number of Fibonacci terms: "))

print("Fibonacci Series:")

for i in range(num):
    print(fibonacci(i), end=" ")