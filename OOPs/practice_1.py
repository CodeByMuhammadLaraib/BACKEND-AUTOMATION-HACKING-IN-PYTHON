class car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.speed = 0

    def accelerate(self):
        self.speed += 10

    def brake(self):
        self.speed = max(0, self.speed -10)

    def info(self):
        return f"{self.brand} {self.model} is on speed {self.speed}Kmh/h."
    
car1 = car("Honda", "Civic")
car2 = car("Toyota", "Corolla")

car1.accelerate()
car1.accelerate()
car2.brake()

print(car1.info())
print(car2.info())