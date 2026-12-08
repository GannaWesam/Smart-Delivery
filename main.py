class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address):
        if description.strip() == "":
            raise ValueError("Description cannot be empty")
        if weight <= 0:
            raise ValueError("Weight must be greater than 0")
        if delivery_fee <= 0:
            raise ValueError("Delivery fee must be greater than 0")
        if destination.strip() == "":
            raise ValueError("Destination cannot be empty")

        self.tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self.delivery_fee = delivery_fee
        self.destination = destination
        self.delivery_address = delivery_address

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee <= 0:
            raise ValueError("Delivery fee must be greater than 0")
        self.delivery_fee = new_fee

    def print_shipment(self):
        print("Tracking Code:", self.tracking_code)
        print("Description:", self.description)
        print("Weight:", self.weight, "KG")
        print("Delivery Fee:", self.delivery_fee, "EGP")
        print("Destination:", self.destination)
        print("Delivery Address:", self.delivery_address)
        print("Estimated Cost:", self.estimated_cost, "EGP")


class StandardShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)

    def print_shipment(self):
        print("Standard Shipment")
        super().print_shipment()


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        if extra_fee < 0:
            raise ValueError("Extra fee cannot be negative")
        self.extra_fee = extra_fee

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5) + self.extra_fee

    def print_shipment(self):
        print("Express Shipment")
        super().print_shipment()
        print("Extra Fee:", self.extra_fee, "EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        if destination_country.strip() == "":
            raise ValueError("Destination country cannot be empty")
        if customs_fee < 0:
            raise ValueError("Customs fee cannot be negative")

        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5) + self.customs_fee

    def print_shipment(self):
        print("International Shipment")
        super().print_shipment()
        print("Destination Country:", self.destination_country)
        print("Customs Fee:", self.customs_fee, "EGP")


class DeliveryCenter:
    def __init__(self, center_name):
        self.center_name = center_name
        self.__shipments = []

    def __getitem__(self, key):
        if type(key) == int:
            if 0 <= key < len(self.__shipments):
                return self.__shipments[key]
            return None
        elif type(key) == str:
            for s in self.__shipments:
                if s.tracking_code == key:
                    return s
            return None

    def add_shipment(self, shipment):
        if len(self.__shipments) < 20:
            self.__shipments.append(shipment)
            print("Shipment Added Successfully.")
        else:
            print("Center is full!")

    def remove_shipment(self, tracking_code):
        for s in self.__shipments:
            if s.tracking_code == tracking_code:
                self.__shipments.remove(s)
                return True
        return False

    def print_all_shipments(self):
        print("====================================")
        print("Delivery Center:", self.center_name)
        print("====================================")
        for s in self.__shipments:
            s.print_shipment()
            print("------------------------------------")


center_name = input("Enter Delivery Center Name: ")
center = DeliveryCenter(center_name)

print("\nEnter Standard Shipment Data:")
code1 = input("Tracking Code: ")
desc1 = input("Description: ")
w1 = float(input("Weight: "))
fee1 = float(input("Delivery Fee: "))
dest1 = input("Destination: ")
addr1 = input("Delivery Address: ")
s1 = StandardShipment(code1, desc1, w1, fee1, dest1, addr1)

print("\nEnter Express Shipment Data:")
code2 = input("Tracking Code: ")
desc2 = input("Description: ")
w2 = float(input("Weight: "))
fee2 = float(input("Delivery Fee: "))
dest2 = input("Destination: ")
addr2 = input("Delivery Address: ")
extra = float(input("Extra Fee: "))
s2 = ExpressShipment(code2, desc2, w2, fee2, dest2, addr2, extra)

print("\nEnter International Shipment Data:")
code3 = input("Tracking Code: ")
desc3 = input("Description: ")
w3 = float(input("Weight: "))
fee3 = float(input("Delivery Fee: "))
dest3 = input("Destination: ")
addr3 = input("Delivery Address: ")
country = input("Destination Country: ")
customs = float(input("Customs Fee: "))
s3 = InternationalShipment(code3, desc3, w3, fee3, dest3, addr3, country, customs)

center.add_shipment(s1)
center.add_shipment(s2)
center.add_shipment(s3)

center.print_all_shipments()

search_code = input("\nEnter tracking code to search: ")
result = center[search_code]
if result != None:
    print("Found:")
    result.print_shipment()
else:
    print("Shipment not found")

remove_code = input("\nEnter tracking code to remove: ")
if center.remove_shipment(remove_code):
    print("Shipment removed")
else:
    print("Shipment not found")

print("\nRemaining Shipments:")
center.print_all_shipments()
