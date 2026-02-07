class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary  # Monthly salary

    def display_annual_salary(self):
        annual = self.salary * 12
        print(f"Employee: {self.name} (ID: {self.emp_id})")
        print(f"Monthly Salary: {self.salary}")
        print(f"Annual Salary: {annual}")

# Usage
emp1 = Employee("E001", "Sara", 5000)
emp1.display_annual_salary()