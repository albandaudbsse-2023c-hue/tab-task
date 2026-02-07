class Person:
    def __init__(self, name):
        self.name = name

class Employee(Person):
    pass

class Manager(Employee):
    def display_manager(self):
        print(f"Manager Name: {self.name}")