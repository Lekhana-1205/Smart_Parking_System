from vehicle import Vehicle,Bike,Car,SUV,Truck

class ParkingSpot:
    def __init__(self,spot_id,size):
        self.spot_id=spot_id
        self.size=size
        self.is_occupied=False
        self.vehicle=None
    def _fits(self,vehicle):
        rules={"Bike":["S","M","L","XL"],
               "Car":["M","L","XL"],
               "SUV":["L","XL"],
               "Truck":["XL"]}
        return self.size in rules[vehicle.__class__.__name__]
    def assign_vehicle(self,vehicle):
        if not self.is_occupied and self._fits(vehicle):
            self.vehicle=vehicle
            self.is_occupied=True
            vehicle.setSpotStatus("Parked")
            print(f"{vehicle.getLicensePlate()} parked at Spot {self.spot_id}")
        else:
            print(f"Cannot park {vehicle.__class__.__name__} at Spot {self.spot_id}")
    def remove_vehicle(self):
        if self.is_occupied:
            print(f"{self.vehicle.getLicensePlate()} removed from Spot {self.spot_id}")
            self.vehicle.setSpotStatus("Not Parked")
            self.vehicle=None
            self.is_occupied=False
        else:
            print(f"Spot {self.spot_id} already free")
