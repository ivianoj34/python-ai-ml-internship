from collections import defaultdict

students = [
    {"name": "Arun", "marks": 85, "dept": "CSE"},
    {"name": "Bala", "marks": 90, "dept": "ECE"},
    {"name": "Charan", "marks": 75, "dept": "CSE"},
    {"name": "David", "marks": 95, "dept": "IT"},
    {"name": "Ezhil", "marks": 80, "dept": "ECE"}
]

# Sort students by marks
students.sort(key=lambda x: x["marks"], reverse=True)

print("--- Students Sorted by Marks ---")

for student in students:
    print(student)

# Group students by department
groups = defaultdict(list)

for student in students:
    groups[student["dept"]].append(student["name"])

print("\n--- Students Grouped by Department ---")

for dept, names in groups.items():
    print(dept, ":", names)