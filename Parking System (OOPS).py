# Parking system using OOPs

class Vehicle:
    def __init__(self, vehicle_number):
        self.vehicle_number = vehicle_number

    def get_type(self):
        return "Vehicle"


class Car(Vehicle):
    def get_type(self):
        return "Car"


class Bike(Vehicle):
    def get_type(self):
        return "Bike"


class ParkingSpot:
    def __init__(self, spot_id):
        self.spot_id = spot_id
        self.is_free = True
        self.vehicle = None

    def park_vehicle(self, vehicle):
        if self.is_free:
            self.vehicle = vehicle
            self.is_free = False
            return True
        return False

    def remove_vehicle(self):
        self.vehicle = None
        self.is_free = True


class ParkingLot:
    def __init__(self, total_spots):
        self.spots = [ParkingSpot(i + 1) for i in range(total_spots)]

    def park(self, vehicle):
        for spot in self.spots:
            if spot.is_free:
                spot.park_vehicle(vehicle)
                print(f"{vehicle.get_type()} ({vehicle.vehicle_number}) parked at spot {spot.spot_id}")
                return
        print("Parking is full!")

    def remove(self, vehicle_number):
        for spot in self.spots:
            if not spot.is_free and spot.vehicle.vehicle_number == vehicle_number:
                spot.remove_vehicle()
                print(f"✅ Vehicle {vehicle_number} removed from spot {spot.spot_id}")
                return
        print("Vehicle not found")

    def available_spots(self):
        free_spots = sum(1 for spot in self.spots if spot.is_free)
        print(f"🟢 Available spots: {free_spots}")



# Main lore


if __name__ == "__main__":
    parking_lot = ParkingLot(2)

    car1 = Car("DL102AS123")
    bike = Bike("DL2313NASD2")
    car2 = Car("DL102AS333")

    parking_lot.park(car1)
    parking_lot.park(car2)
    parking_lot.park(bike)

    parking_lot.available_spots()

    parking_lot.remove("DL102AS333")
    parking_lot.available_spots()
