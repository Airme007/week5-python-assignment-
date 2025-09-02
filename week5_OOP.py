
# Assignment 1: Custom Class

class Smartphone:
    def __init__(self, brand, model, storage):
        # attributes
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number} ")

    def info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage"


# Child class that inherits from Smartphone
class Smartwatch(Smartphone):
    def __init__(self, brand, model, storage, waterproof):
        # call parent constructor with super()
        super().__init__(brand, model, storage)
        self.waterproof = waterproof
    
    # Method specific to smartwatch
    def track_steps(self, steps):
        print(f"{self.brand} {self.model} tracked {steps} steps ")

    # Polymorphism example: overriding info()
    def info(self):
        return f"{self.brand} {self.model} (Smartwatch) - Waterproof: {self.waterproof}"



# Activity 2: Polymorphism Challenge

class Animal:
    def move(self):
        print("This animal moves in some way...")

class Dog(Animal):
    def move(self):
        print("Dog is running")

class Bird(Animal):
    def move(self):
        print("Bird is flying ")

class Fish(Animal):
    def move(self):
        print("Fish is swimming")



# Main Program

if __name__ == "__main__":
    # --- Assignment 1 Demo ---
    print("=== Smartphone & Smartwatch Example ===")
    phone1 = Smartphone("Apple", "iPhone 15", 256)
    watch1 = Smartwatch("Samsung", "Galaxy Watch", 16, True)

    print(phone1.info())
    phone1.call("123-456-7890")

    print(watch1.info())
    watch1.track_steps(5000)

    # --- Activity 2 Demo ---
    print("\n=== Animal Polymorphism Example ===")
    animals = [Dog(), Bird(), Fish()]

    for a in animals:
        a.move()
