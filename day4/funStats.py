def statistics(marks):
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    return average, highest, lowest


marks = []

n = int(input("Enter number of students: "))

for i in range(n):
    mark = int(input("Enter mark: "))
    marks.append(mark)

avg, high, low = statistics(marks)

print("Average:", avg)
print("Highest Mark:", high)
print("Lowest Mark:", low)