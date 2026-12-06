class vehicle:
    def __init__(self,milage,speed):
        self.milage=milage
        self.speed=speed
car=vehicle(10,100)
print("The milage of the car is",car.milage)
print("The max speed of this car is",car.speed)