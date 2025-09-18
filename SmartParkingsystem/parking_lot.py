from parking_spot import ParkingSpot
from vehicle import Bike,Car,SUV,Truck

class ParkingLot:
    def __init__(self):
        self.spots=[]
    def add_spot(self,spot):
        self.spots.append(spot)
    def show_spots(self):
        for spot in self.spots:
            status="Occupied" if spot.is_occupied else "Free"
            print(f"Spot {spot.spot_id} ({spot.size}) → {status}")
    def park_vehicle(self,vehicle):
        for spot in self.spots:
            if not spot.is_occupied and self.is_spot_suitable(vehicle,spot.size):
                spot.assign_vehicle(vehicle)
                return
        print("No suitable spot available!")
    def unpark_vehicle(self,license_plate,hours):
        for spot in self.spots:
            if spot.is_occupied and spot.vehicle.getLicensePlate()==license_plate:
                fee=spot.vehicle.calculate_parking_fee(hours)
                spot.remove_vehicle()
                return fee
        print("Vehicle not found!")
        return 0
    def is_spot_suitable(self,vehicle,size):
        if isinstance(vehicle,Bike) and size in ["S","M","L","XL"]:
            return True
        if isinstance(vehicle,Car) and size in ["M","L","XL"]:
            return True
        if isinstance(vehicle,SUV) and size in ["L","XL"]:
            return True
        if isinstance(vehicle,Truck) and size=="XL":
            return True
        return False
    def display_status(self):
        for spot in self.spots:
            if spot.is_occupied:
                v=spot.vehicle
                print(f"Spot {spot.spot_id} ({spot.size}) -> {v.__class__.__name__} {v.getLicensePlate()} ({v.getOwnerName()})")
            else:
                print(f"Spot {spot.spot_id} ({spot.size}) -> Empty")
