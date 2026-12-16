
# Week 1 Assessment - Task 1
# Python Core, OOP and Error Handling

import csv
from pathlib import Path

# Load the employee dataset
file_path = Path(__file__).resolve().parents[1] / "data" / "employees.csv"

with open(file_path, "r", encoding="utf-8") as file:
    employees = list(csv.DictReader(file))

for employee in employees:
    employee["salary"] = int(employee["salary"])


# 1. Bonus calculation using args and kwargs

def bonus(salary, rate=0.1, *extras, **options):
    total = salary * rate + sum(extras)

    if "cap" in options:
        total = min(total, options["cap"])

    return total


print("1. BONUS CALCULATION")
print("Default bonus:", bonus(50000))
print("Bonus with extras:", bonus(50000, 0.1, 1000, 500))
print("Capped bonus:", bonus(50000, 0.1, 1000, cap=5500))


# 2. Custom exception

class InvalidSalaryError(Exception):
    pass


# 3. Employee class

class Employee:

    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"


# 4. Manager class using inheritance

class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"{super().get_details()}, Team size: {self.team_size}"


print("\n2. EMPLOYEE AND MANAGER DETAILS")

employee = Employee("Arun", 30000)
manager = Manager("Karthik", 90000, 5)

print(employee.get_details())
print("Annual salary:", employee.annual_salary())

print(manager.get_details())
print("Manager annual salary:", manager.annual_salary())


# 5. Exception handling

print("\n3. EXCEPTION HANDLING")

try:
    invalid_employee = Employee("Test Employee", -500)

except InvalidSalaryError as error:
    print("Error:", error)

finally:
    print("Transaction finished")


# 6. List comprehension

print("\n4. LIST COMPREHENSION")

high_earners = [
    emp["name"]
    for emp in employees
    if emp["salary"] > 50000
]

print("Above 50000:", high_earners)


# 7. Map and lambda - 10% salary increase

print("\n5. SALARY INCREASE")

raised_salaries = list(
    map(lambda emp: round(emp["salary"] * 1.10, 2), employees)
)

for emp, new_salary in zip(employees, raised_salaries):
    print(emp["name"], ":", new_salary)


# 8. Filter - Chennai employees

print("\n6. FILTER CHENNAI EMPLOYEES")

chennai_employees = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)

chennai_names = [emp["name"] for emp in chennai_employees]

print("Chennai:", chennai_names)


# 9. Break and continue

print("\n7. BREAK AND CONTINUE")

# A temporary zero-salary record demonstrates continue.
# The original employee dataset remains unchanged.

test_employees = [
    {"name": "Test Employee", "salary": 0}
] + employees

for emp in test_employees:

    if emp["salary"] == 0:
        print("Skipping zero salary:", emp["name"])
        continue

    if emp["salary"] > 85000:
        print("Stopping at:", emp["name"], emp["salary"])
        break

    print(emp["name"], emp["salary"])


print("\nTask 1 completed successfully.")
