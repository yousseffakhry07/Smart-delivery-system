# Classes
    # Create Classes
#1.
import copy
class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = int(building_number)
    def get_full_address(self):
        return f"Building {self.building_number}, {self.street}, {self.city}"
    def __str__(self):
        return self.get_full_address()
#2.
class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code.strip()
        if not description.strip():
            print("Description cannot be empty.")
        self.__description = description.strip()
        if weight <= 0:
            print("Weight must be greater than 0.")
        self.__weight = float(weight)
        if delivery_fee < 0:
            self.__delivery_fee = 0.0
        else:
            self.__delivery_fee = float(delivery_fee)
        self.destination = destination

    def get_tracking_code(self):
        return self.__tracking_code
    def get_description(self):
        return self.__description
    def set_description(self, description):
        if description.strip():
            self.__description = description.strip()
        else:
            print("Description cannot be empty.")
    def get_weight(self):
        return self.__weight
    def set_weight(self, weight):
        if weight > 0:
            self.__weight = float(weight)
        else:
            print("Weight must be greater than 0.")
    def get_delivery_fee(self):
        return self.__delivery_fee
    def __set_delivery_fee(self, fee):
        self.__delivery_fee = float(fee)
    def get_destination(self):
        return self.destination
    def set_destination(self, destination):
        self.destination = destination

    def get_estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.__set_delivery_fee(new_fee)
            return True
        return False

    def print_shipment(self):
        print("-" * 40)
        print("Tracking Code :", self.__tracking_code)
        print("Description   :", self.__description)
        print("Weight        :", self.__weight)
        print("Delivery Fee  :", self.__delivery_fee)
        print("Destination   :", self.destination.get_full_address())
        print("Estimated Cost:", self.get_estimated_cost())
        print("-" * 40)
#3.
class DeliveryCenter:
    def __init__(self):
        self.__max_capacity = 10
        self.__shipments = [None] * self.__max_capacity
    def indexer(self, index, shipment=None):
        if index < 0 or index >= self.__max_capacity:
            return None
        if shipment is not None:
            self.__shipments[index] = shipment
            return self.__shipments[index]
        return self.__shipments[index]
    def add_shipment(self, shipment):
        for i in range(self.__max_capacity):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False
    def find_by_tracking_code(self, tracking_code):
        target = tracking_code.strip().lower()
        for item in self.__shipments:
            if item is not None and item.get_tracking_code().lower() == target:
                return item
        return None

#main
def __main__():
    #a
    center = DeliveryCenter()
    # b & c
    print("=== Enter Details for 3 Shipments ===")
    for i in range(1, 4):
        print(f"\n Enter Shipment #{i} Data:")
        tracking_code = input("Tracking Code: ").strip()
        description = input("Description: ").strip()
        weight = float(input("Weight: "))
        while weight <= 0:
            print("Weight must be greater than 0. Please enter another weight.")
            weight = float(input("Weight: "))
        delivery_fee = float(input("Delivery Fee: "))
        while delivery_fee < 0:
            print("Delivery fee cannot be less than 0. Enter 0 or another delivery fee.")
            delivery_fee = float(input("Delivery Fee: "))
        city = input("City: ").strip()
        street = input("Street: ").strip()
        building_number = int(input("Building Number: "))

        address = DeliveryAddress(city, street, building_number)
        shipment = Shipment(tracking_code, description, weight, delivery_fee, address)

        if center.add_shipment(shipment):
            print("Shipment added successfully.")
        else:
            print("Delivery center is full.")
    # d.
    print("\n=== Stored Shipments ===")
    for idx in range(3):
        s = center.indexer(idx)
        if s is not None:
            s.print_shipment()
    # e & f.
    search_code = input("\nEnter a tracking code to search: ").strip()
    found = center.find_by_tracking_code(search_code)
    if found is not None:
        print("\nShipment Found:")
        found.print_shipment()
    else:
        print("Shipment not found")
    # g.
    print("\n=== DeliveryAddress class Copy  ===")
    addr1 = DeliveryAddress("Cairo", "Tahrir Street", 10)
    addr2 = copy.copy(addr1)
    addr2.city = "Alexandria"
    addr2.building_number = 25
    print("Original Address :", addr1.get_full_address())
    print("Modified Copy    :", addr2.get_full_address())

__main__()