import csv

INPUT_FILE = "students.csv"
OUTPUT_FILE = "report.csv"

def main():
    students = []

    try:
        with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                students.append({
                    "name": row["name"],
                    "marks": float(row["marks"])
                })
    except FileNotFoundError:
        print("students.csv was not found. Keep it in the same folder as this program.")
        return
    except (KeyError, ValueError):
        print("Check that students.csv has valid 'name' and 'marks' columns.")
        return

    if not students:
        print("No student records found.")
        return

    count = len(students)
    average = sum(student["marks"] for student in students) / count
    topper = max(students, key=lambda student: student["marks"])

    print("Student count:", count)
    print("Average marks:", round(average, 2))
    print("Topper:", topper["name"], "-", topper["marks"])

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["student_count", "average_marks", "topper", "topper_marks"])
        writer.writerow([count, round(average, 2), topper["name"], topper["marks"]])

    print("Summary written to report.csv")

if __name__ == "__main__":
    main()
