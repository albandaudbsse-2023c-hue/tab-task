class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary
    def update_salary(self, new_salary):
        if new_salary > 0:
            self.__salary = new_salary
        else:
            print("Invalid salary amount.")
    def display_salary(self):
        print(f"Employee: {self.name}, Salary: {self.__salary}")