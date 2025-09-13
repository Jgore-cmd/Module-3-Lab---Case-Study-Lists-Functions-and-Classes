# Superclass
class Vehicle:
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type

#Subclass
class Automobile(Vehicle):
    def __init__(self, vehicle_type, year, make, model, doors, roof):
        super().__init__(vehicle_type)
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof

#Main
def main():
    print("Enter details for your vehicle: ")

vehicle_type = input("Vehicle type (car, truck, plane, boat, broomstick): ")
year = input("Year: ")
make = input("Make: ")
model = input("Model: ")
doors = input("Number of doors (2 or 4): ")
roof = input("Type of roof (solid or sun roof): ")

#Create auto object
vehicle = Automobile(vehicle_type, year, make, model, doors, roof)

#output
print("\nVehicle Details: ")
print(f" Vehicle type: {vehicle.vehicle_type}")
print(f" Year: {vehicle.year}")
print(f" Make: {vehicle.make}")
print(f" Model: {vehicle.model}")
print(f" Number of doors: {vehicle.doors}")
print(f" Type of roof: {vehicle.roof}")

#Run
if __name__ == "__main__":
    main()
        