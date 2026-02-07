class Device:
    category = "Electronic"

class Computer(Device):
    type = "Computing Machine"

class Laptop(Computer):
    def __init__(self, brand):
        self.brand = brand
    
    def display(self):
        print(f"Brand: {self.brand}, Category: {self.category}, Type: {self.type}")