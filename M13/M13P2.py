# Module 13 - Problem 2: Three grades per student
students = {
    "Alex": [92, 89, 94],
    "Jordan": [85, 88, 82],
    "Taylor": [78, 84, 80],
    "Morgan": [95, 91, 97],
    "Casey": [88, 90, 86],
}


def student_averages(grade_dictionary):
    """Return a list of [student name, average grade] pairs."""
    averages = []
    for name, grades in grade_dictionary.items():
        averages.append([name, sum(grades) / len(grades)])
    return averages


averages = student_averages(students)
print(f"{'Student Name':<18}{'Average':>10}")
print("-" * 28)
for name, average in averages:
    print(f"{name:<18}{average:>10.2f}")

print("\nClass average for each grade:")
for grade_index in range(3):
    class_average = sum(grades[grade_index] for grades in students.values()) / len(students)
    print(f"Grade {grade_index + 1}: {class_average:.2f}")
