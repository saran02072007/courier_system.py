# Courier Management System

import random

# Class to store courier details
class Courier:
    def __init__(self, sender, receiver, address, weight, delivery_type):
        self.sender = sender
        self.receiver = receiver
        self.address = address
        self.weight = weight
        self.delivery_type = delivery_type
        self.tracking_id = self.generate_tracking_id()

    def generate_tracking_id(self):
        return "TRK" + str(random.randint(1000, 9999))


# Class to calculate charges
class ChargeCalculator:
    def calculate_charge(self, weight, delivery_type):
        base_rate = 50
        charge = base_rate + (weight * 10)

        if delivery_type.lower() == "express":
            charge += 100

        return charge


# Class to manage courier services
class CourierService:
    def __init__(self):
        self.couriers = []

    def add_courier(self):
        sender = input("Enter Sender Name: ")
        receiver = input("Enter Receiver Name: ")
        address = input("Enter Address: ")
        weight = float(input("Enter Package Weight: "))
        delivery_type = input("Enter Delivery Type (Standard/Express): ")

        courier = Courier(sender, receiver, address, weight, delivery_type)

        calculator = ChargeCalculator()
        charge = calculator.calculate_charge(weight, delivery_type)

        self.couriers.append(courier)

        print("\nCourier Booked Successfully!")
        print("Tracking ID:", courier.tracking_id)
        print("Delivery Charge:", charge)

    def track_courier(self):
        tid = input("Enter Tracking ID: ")
        found = False

        for courier in self.couriers:
            if courier.tracking_id == tid:
                print("\nCourier Details:")
                print("Sender:", courier.sender)
                print("Receiver:", courier.receiver)
                print("Address:", courier.address)
                print("Status: In Transit")
                found = True

        if not found:
            print("Tracking ID not found!")


# Main Program
def main():
    service = CourierService()

    while True:
        print("\n--- Courier Management System ---")
        print("1. Book Courier")
        print("2. Track Courier")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            service.add_courier()
        elif choice == "2":
            service.track_courier()
        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
