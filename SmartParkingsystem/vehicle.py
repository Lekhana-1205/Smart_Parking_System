'''Smart Parking System:
• Create classes Vehicle, ParkingSpot, and ParkingLot.
• Create multiple objects (vehicles, spots, parking lot).
• Demonstrate object creation, attribute initialization, and method calls.
• Make sensitive attributes private (e.g., license plate, owner name, spot status).
• Provide getter/setter methods to access/update them safely.
• Show that direct access fails but methods work.
• Vehicle is the base class.
• Derived classes:
Bike (extra attribute: helmet_required)
Car (extra attribute: seats)
SUV (extra attribute: four_wheel_drive)
Truck (extra attribute: max_load_capacity)
• Each child class overrides display() to print its own details.
• Create a list of different vehicle objects (Bike, Car, SUV, Truck).
• Iterate and call display() → each object responds differently.
• Implement a calculate_parking_fee() method:
Bike → ₹20/hour
Car → ₹50/hour
SUV → ₹70/hour
Truck → ₹100/hour
• Demonstrate runtime polymorphism by calling the method on different objects.
• Create an abstract class/interface Payment (using abc module).
• Define an abstract method process_payment(amount).
• Create child classes:
CashPayment
CardPayment
UPIPayment
• Demonstrate abstraction by processing payments differently (just print “Paid ₹X via UPI”).
Task 1: Vehicle Classes
Implement base and derived vehicle classes with encapsulation.
Override display() and calculate_parking_fee().
Task 2: ParkingSpot Class
Implement ParkingSpot with size restrictions (S, M, L, XL).
Methods: assign_vehicle(), remove_vehicle().
Ensure vehicle type fits correct spot size (Bike → S+, Car → M+, SUV → L+, Truck → XL only).
Task 3: ParkingLot Class
Store multiple parking spots.
Methods:
add_spot() → add new parking spots.
show_spots() → display all spots and their status.
park_vehicle(vehicle) → find suitable spot and park.
unpark_vehicle(vehicle) → remove from spot and calculate fee.
Task 4: Payment (Abstraction + Polymorphism)
When un-parking a vehicle, calculate fee (based on hours).
Ask user for payment method → process payment using appropriate child class.
Task 5: Main Program
Create a parking lot with mixed spots.
Create multiple vehicle objects.
Park/unpark vehicles.
Demonstrate encapsulation, inheritance, polymorphism, and abstraction throughout.'''

from abc import ABC

class Vehicle(ABC):
    def __init__(self,licensePlate,ownerName,spotStatus="Not Parked"):
        self.__licensePlate=licensePlate
        self.__ownerName=ownerName
        self.__spotStatus=spotStatus
    def getLicensePlate(self):
        return self.__licensePlate
    def getOwnerName(self):
        return self.__ownerName
    def getSpotStatus(self):
        return self.__spotStatus
    def setLicensePlate(self,licensePlate):
        self.__licensePlate=licensePlate
    def setOwnerName(self,ownerName):
        self.__ownerName=ownerName
    def setSpotStatus(self,status):
        self.__spotStatus=status
    def display(self):
        print(f"license plate:{self.__licensePlate}\nOwner:{self.__ownerName}\nSpot status:{self.__spotStatus}")
    def calculate_parking_fee(self,hours):
        return 0

class Bike(Vehicle):
    def __init__(self,licensePlate,ownerName,spotStatus="Not Parked",helmet_required=True):
        super().__init__(licensePlate,ownerName,spotStatus)
        self.helmet_required=helmet_required
    def display(self):
        print(f"Bike plate:{self.getLicensePlate()}\nOwner:{self.getOwnerName()}\nSpot status:{self.getSpotStatus()}\nHelmet:{self.helmet_required}")
    def calculate_parking_fee(self,hours):
        return 20*hours

class Car(Vehicle):
    def __init__(self,licensePlate,ownerName,spotStatus="Not Parked",seats=4):
        super().__init__(licensePlate,ownerName,spotStatus)
        self.seats=seats
    def display(self):
        print(f"Car plate:{self.getLicensePlate()}\nOwner:{self.getOwnerName()}\nSpot status:{self.getSpotStatus()}\nSeats:{self.seats}")
    def calculate_parking_fee(self,hours):
        return 50*hours

class SUV(Vehicle):
    def __init__(self,licensePlate,ownerName,spotStatus="Not Parked",four_wheel_drive=True):
        super().__init__(licensePlate,ownerName,spotStatus)
        self.four_wheel_drive=four_wheel_drive
    def display(self):
        print(f"SUV plate:{self.getLicensePlate()}\nOwner:{self.getOwnerName()}\nSpot status:{self.getSpotStatus()}\n4WD:{self.four_wheel_drive}")
    def calculate_parking_fee(self,hours):
        return 70*hours

class Truck(Vehicle):
    def __init__(self,licensePlate,ownerName,spotStatus="Not Parked",max_load_capacity=1000):
        super().__init__(licensePlate,ownerName,spotStatus)
        self.max_load_capacity=max_load_capacity
    def display(self):
        print(f"Truck plate:{self.getLicensePlate()}\nOwner:{self.getOwnerName()}\nSpot status:{self.getSpotStatus()}\nMax Load:{self.max_load_capacity}kg")
    def calculate_parking_fee(self,hours):
        return 100*hours
