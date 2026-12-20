# Name: Tanisha Urkude
# Roll No: RU-25-11518
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def role(self):
        return "Employee"

    def display_info(self):
        return (f"{self.emp_id:<7}{self.name:<16}{self.department:<12}"
                f"{self.role():<10}{self.calculate_salary():>12,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct, da_pct, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = base_salary * hra_pct / 100
        self.da = base_salary * da_pct / 100
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def role(self):
        return "Full-Time"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def role(self):
        return "Part-Time"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)

    def role(self):
        return "Intern"


staff = [
    FullTimeEmployee("E001", "Dr. Mehta", "Physics", 60000, 20, 10, 5000),
    FullTimeEmployee("E002", "Prof. Rao", "Computer", 75000, 20, 10, 8000),
    PartTimeEmployee("E003", "Anita Joshi", "Maths", 500, 80),
    PartTimeEmployee("E004", "Rahul Verma", "English", 450, 64),
    Intern("E005", "Sneha Patil", "Computer", 10000, 90),
    Intern("E006", "Karan Singh", "Physics", 8000, 75),
]

print("=" * 61)
print("             MONTHLY PAYROLL REPORT")
print("=" * 61)
print(f"{'ID':<7}{'Name':<16}{'Dept':<12}{'Type':<10}{'Salary (Rs)':>12}")
print("-" * 61)
total = 0
for emp in staff:  # polymorphic call
    print(emp.display_info())
    total += emp.calculate_salary()
print("-" * 61)
print(f"{'TOTAL EXPENDITURE':<45}{total:>16,.2f}")
