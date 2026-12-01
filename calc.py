
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print(f"Addition: {num1 + num2:.2f}")
print(f"Subtraction: {num1 - num2:.2f}")
print(f"Multiplication: {num1 * num2:.2f}")

if num2 != 0:
    print(f"Division: {num1 / num2:.2f}")
    print(f"Floor Division: {num1 // num2:.2f}")
    print(f"Modulo: {num1 % num2:.2f}")
else:
    print("Division, floor division and modulo are not possible.")

print(f"Power: {num1 ** num2:.2f}")
