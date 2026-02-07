class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

class Car(Vehicle):
    def display_info(self):
        print(f"Car Brand: {self.brand}, Model: {self.model}")