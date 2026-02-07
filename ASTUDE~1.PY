class Academics:
    def __init__(self, subject):
        self.subject = subject

class Sports:
    def __init__(self, sport_name):
        self.sport_name = sport_name

class Student(Academics, Sports):
    def __init__(self, name, subject, sport_name):
        Academics.__init__(self, subject)
        Sports.__init__(self, sport_name)
        self.name = name

    def display_activity(self):
        print(f"{self.name} studies {self.subject} and plays {self.sport_name}.")