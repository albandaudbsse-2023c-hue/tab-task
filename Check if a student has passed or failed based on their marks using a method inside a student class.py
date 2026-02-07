class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks  # Expecting a list of 3 marks

    def get_average(self):
        avg = sum(self.marks) / len(self.marks)
        return avg

    def check_status(self):
        avg = self.get_average()
        if avg >= 50:
            return "Passed"
        else:
            return "Failed"

# Usage
s1 = Student("Zain", [85, 42, 78])
print(f"Student: {s1.name}")
print(f"Average: {s1.get_average():.2f}")
print(f"Status: {s1.check_status()}")