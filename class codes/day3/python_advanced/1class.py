class Car:

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.speed = 0

    def accelerate(self, amount):
        self.speed += amount

    def display_status(self):
        print(f"{self.brand} {self.model}: {self.speed} km/h")


car1 = Car ("Tesla", "Model 3")
car2 = Car("BMW", "X5") 

car1.accelerate(40) 
car2.accelerate(60)

car1.display_status()
car2.display_status() 


