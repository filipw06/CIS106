# Module 13 - Problem 1: Student grades dictionary
students = {
    "Alex": 92,
    "Jordan": 85,
    "Taylor": 78,
    "Morgan": 95,
    "Casey": 88,
}

print(f"{'Student Name':<18}{'Grade':>8}")
print("-" * 26)
for name, grade in students.items():
    print(f"{name:<18}{grade:>8}")

class_average = sum(students.values()) / len(students)
print("-" * 26)
print(f"{'Class Average':<18}{class_average:>8.2f}")
