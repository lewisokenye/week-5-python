# Assignment 1: Design Your Own Class

class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = 100  

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}.")

    def charge(self):
        self.battery = 100
        print(f"{self.brand} {self.model} is now fully charged!")

    def info(self):
        print(f"Smartphone: {self.brand} {self.model}, Storage: {self.storage}GB, Battery: {self.battery}%")

# Inheritance: GamingPhone extends Smartphone
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, cooling_system):
        # Call parent constructor
        super().__init__(brand, model, storage)
        self.cooling_system = cooling_system

    # Polymorphism: overriding call method
    def call(self, number):
        print(f"{self.brand} {self.model} (Gaming Mode) calling {number} with high performance.")

    def play_game(self, game):
        self.battery -= 20
        print(f"Playing {game}  on {self.brand} {self.model}. Battery now has moved to {self.battery}%")

phone1 = Smartphone("Samsung", "S24", 256)
phone1.info()
phone1.call("0710543269")

gphone = GamingPhone("Asus", "ROG 8", 512, "Liquid Cooling")
gphone.info()
gphone.call("0746953269")
gphone.play_game("E-Football 2025")

# Activity 2: Polymorphism Challenge
class Vehicle:
    def move(self):
        print("The Vehicle is somehow moving.")

class Car(Vehicle):
    def move(self):
        print("Driving!")

class Plane(Vehicle):
    def move(self):
        print("Flying!")

car = Car()
plane = Plane()

car.move()
plane.move()