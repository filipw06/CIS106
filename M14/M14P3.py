# Module 14 - Problem 3: Student class with district rate dictionary

class Student:
    tuition_rates = {"I": 250.00, "O": 500.00, "X": 800.00, "G": 250.00}

    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()
        self.enrolled_credits = enrolled_credits

    def calculate_tuition(self):
        rate = self.tuition_rates[self.district_code]
        return self.enrolled_credits * rate


students = [
    Student("Alex", "Rivera", "I", 12),
    Student("Taylor", "Morgan", "O", 9),
    Student("Casey", "Lee", "X", 15),
    Student("Jamie", "Patel", "G", 6)
]
print("STUDENT TUITION BY DISTRICT")
print(f"{'Student':<20}{'District':<12}{'Credits':<10}{'Tuition':>12}")
print("-" * 54)
for student in students:
    name = student.first_name + " " + student.last_name
    print(f"{name:<20}{student.district_code:<12}{student.enrolled_credits:<10}${student.calculate_tuition():>11,.2f}")
