
print("UNIT CONVERTER")
print("1. Kilometers to Miles")
print("2. Celsius to Fahrenheit")
print("3. Kilograms to Pounds")

choice = int(input("Enter your choice: "))

if choice == 1:
    km = float(input("Enter kilometers: "))
    miles = km * 0.621371
    print(f"Miles: {miles:.2f}")

elif choice == 2:
    celsius = float(input("Enter Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"Fahrenheit: {fahrenheit:.2f}")

elif choice == 3:
    kg = float(input("Enter kilograms: "))
    pounds = kg * 2.20462
    print(f"Pounds: {pounds:.2f}")

else:
    print("Invalid choice")
