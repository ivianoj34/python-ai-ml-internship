
list1 = []
list2 = []

n1 = int(input("Enter number of elements in first list: "))

for i in range(n1):
    value = int(input("Enter element: "))
    list1.append(value)

n2 = int(input("Enter number of elements in second list: "))

for i in range(n2):
    value = int(input("Enter element: "))
    list2.append(value)

set1 = set(list1)
set2 = set(list2)

common = set1 & set2
unique1 = set1 - set2
unique2 = set2 - set1

print("First List:", list1)
print("Second List:", list2)
print("Common Elements:", common)
print("Unique Elements in First List:", unique1)
print("Unique Elements in Second List:", unique2)
