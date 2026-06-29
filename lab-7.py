from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def calculate_rental_cost(self, hours):
        pass

    @abstractmethod
    def get_vehicle_type(self):
        pass

class Car(Vehicle):
    def __init__(self, model, rental_rate_per_hour):
        self.model = model
        self.rental_rate_per_hour = rental_rate_per_hour

    def calculate_rental_cost(self, hours):
        return self.rental_rate_per_hour * hours

    def get_vehicle_type(self):
        return "Car"

class Bike(Vehicle):
    def __init__(self, model, rental_rate_per_hour):
        self.model = model
        self.rental_rate_per_hour = rental_rate_per_hour

    def calculate_rental_cost(self, hours):
        return self.rental_rate_per_hour * hours

    def get_vehicle_type(self):
        return "Bike"

class Truck(Vehicle):
    def __init__(self, model, rental_rate_per_hour):
        self.model = model
        self.rental_rate_per_hour = rental_rate_per_hour

    def calculate_rental_cost(self, hours):
        return self.rental_rate_per_hour * hours

    def get_vehicle_type(self):
        return "Truck"

class RentalService:
    def __init__(self):
        self.vehicles = {
            "car1": Car("Dodge Charger", 50),
            "bike1": Bike("Mountain Bike", 20),
            "truck1": Truck("Ford F-150", 100)
        }
        # Add more vehicles as needed

    def list_available_vehicles(self):
        print("Available Vehicles:")
        for vehicle_id, vehicle in self.vehicles.items():
            print(f"- {vehicle_id}: {vehicle.get_vehicle_type()} ({vehicle.model})")

    def calculate_total_rental_cost(self, selected_vehicles, hours):
        total_cost = 0
        for vehicle_id in selected_vehicles:
            vehicle = self.vehicles.get(vehicle_id)
            if vehicle:
                total_cost += vehicle.calculate_rental_cost(hours)
            else:
                print(f"Vehicle '{vehicle_id}' not found.")
        return total_cost

    def apply_discount(self, total_cost, hours):
        if hours > 24:
            discount = total_cost * 0.1  # 10% discount for rentals over 24 hours
            return total_cost - discount
        return total_cost


rental_service = RentalService()
rental_service.list_available_vehicles()

selected_vehicles = ["car1", "bike1"]
hours = 10
total_cost = rental_service.calculate_total_rental_cost(selected_vehicles, hours)
discounted_cost = rental_service.apply_discount(total_cost, hours)

print(f"\nTotal rental cost: ${total_cost}")
print(f"Discounted rental cost: ${discounted_cost}")

selected_vehicles = ["car1", "truck1"]
hours = 48
total_cost = rental_service.calculate_total_rental_cost(selected_vehicles, hours)
discounted_cost = rental_service.apply_discount(total_cost, hours)

print(f"\nTotal rental cost: ${total_cost}")
print(f"Discounted rental cost: ${discounted_cost}")