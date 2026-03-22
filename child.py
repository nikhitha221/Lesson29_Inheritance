class Vehicle:
    def __init__ (self, maxspeed, name, mileage):
        self.maxspeed = maxspeed
        self.name = name
        self.mileage = mileage

class Bus(Vehicle):
    pass

school_bus = Bus(180, "Volo", 13)
print("The maximum speed is:", school_bus.maxspeed, "The name is:", school_bus.name, "The mileage of the bus is:", school_bus.mileage)