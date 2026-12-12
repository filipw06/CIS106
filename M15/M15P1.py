class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def bonus(self, rate):
        return self.salary * rate


class Manager(Employee):
    def long_term_bonus(self):
        return self.salary * 0.40


def main():
    employees = [Employee('Alex', 45000), Employee('Sam', 55000)]
    managers = [Manager('Jordan', 80000), Manager('Taylor', 95000)]
    for employee in employees:
        print('Employee:', employee.name)
        print(f'Salary: ${employee.salary:,.2f}')
        print(f'Bonus (10%): ${employee.bonus(0.10):,.2f}\n')
    for manager in managers:
        print('Manager:', manager.name)
        print(f'Salary: ${manager.salary:,.2f}')
        print(f'Bonus (10%): ${manager.bonus(0.10):,.2f}')
        print(f'Long term bonus: ${manager.long_term_bonus():,.2f}\n')


main()
