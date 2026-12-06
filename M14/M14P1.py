# Module 14 - Problem 1: Employee class and bonus
# The class video was not provided; this is a simple Employee class example.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_bonus(self, bonus_rate):
        return bonus_rate * self.salary


employee = Employee("Jordan Smith", 52000.00)
print("EMPLOYEE BONUS")
print("Employee:", employee.name)
print(f"Salary: ${employee.salary:,.2f}")
bonus_rate = float(input("Enter bonus rate (example: 0.10 for 10%): "))
print(f"Bonus rate: {bonus_rate:.1%}")
print(f"Employee bonus: ${employee.calculate_bonus(bonus_rate):,.2f}")
