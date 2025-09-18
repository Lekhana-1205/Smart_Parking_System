from vehicle import Bike,Car,SUV,Truck
from parking_spot import ParkingSpot
from parking_lot import ParkingLot
from payment import CashPayment,CardPayment,UPIPayment

if __name__=="__main__":
    lot=ParkingLot()
    lot.add_spot(ParkingSpot(1,"S"))
    lot.add_spot(ParkingSpot(2,"M"))
    lot.add_spot(ParkingSpot(3,"L"))
    lot.add_spot(ParkingSpot(4,"XL"))

    bike=Bike("TS09AB1234","Alice",helmet_required=True)
    car=Car("AP28CD5678","Bob",seats=4)
    suv=SUV("KA01EF9101","Charlie",four_wheel_drive=True)
    truck=Truck("MH12GH3456","David",max_load_capacity=15000)

    vehicles=[bike,car,suv,truck]
    print("\n--- Vehicle Info ---")
    for v in vehicles:
        v.display()

    print("\n--- Parking Vehicles ---")
    for v in vehicles:
        lot.park_vehicle(v)
    lot.show_spots()

    print("\n--- Unparking Vehicles with Payment ---")
    fee=lot.unpark_vehicle("AP28CD5678",3)  # Car parked 3 hours
    if fee>0:
        payment=UPIPayment()
        payment.pay(fee)

    print("\n--- Parking Lot Status ---")
    lot.display_status()
