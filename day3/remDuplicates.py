
n = int(input("Enter number of elements: "))

numbers = []

for i in range(n):
    value = int(input(f"Enter element {i + 1}: "))
    numbers.append(value)

unique = []
seen = set()

for num in numbers:
    if num not in seen:
        unique.append(num)
        seen.add(num)

print("Original List:", numbers)
print("List after removing duplicates:", unique)
