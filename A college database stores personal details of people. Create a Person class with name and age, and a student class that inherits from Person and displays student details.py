class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
class Student(Person):
    def display_student(self):
        print(f"Name: {self.name}, Age: {self.age}")