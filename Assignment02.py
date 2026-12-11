class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self._tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self._delivery_fee = delivery_fee if delivery_fee > 0 else 0
        self.destination = destination

    @property
    def tracking_code(self):
        return self._tracking_code

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if value and value.strip() != "":
            self._description = value.strip()
        else:
            self._description = "No description"

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if value > 0:
            self._weight = value
        else:
            self._weight = 1

    @property
    def delivery_fee(self):
        return self._delivery_fee

    @delivery_fee.setter
    def delivery_fee(self, value):
        if value > 0:
            self._delivery_fee = value

    @property
    def estimated_cost(self):
        return self._delivery_fee + (self._weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self._delivery_fee = new_fee

    def print_shipment(self):
        print(f"Tracking Code: {self.tracking_code}")
        print(f"Description: {self.description}")
        print(f"Weight: {self.weight} KG")
        print(f"Delivery Fee: {self.delivery_fee} EGP")
        print(f"Destination: {self.destination.get_full_address()}")
        print(f"Estimated Cost: {self.estimated_cost} EGP")


class StandardShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.extra_fee = extra_fee

    @property
    def extra_fee(self):
        return self._extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        if value >= 0:
            self._extra_fee = value
        else:
            self._extra_fee = 0

    @property
    def estimated_cost(self):
        return self._delivery_fee + (self._weight * 5) + self._extra_fee

    def print_shipment(self):
        print(f"Tracking Code: {self.tracking_code}")
        print(f"Description: {self.description}")
        print(f"Weight: {self.weight} KG")
        print(f"Delivery Fee: {self.delivery_fee} EGP")
        print(f"Extra Fee: {self.extra_fee} EGP")
        print(f"Destination: {self.destination.get_full_address()}")
        print(f"Estimated Cost: {self.estimated_cost} EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self):
        return self._destination_country

    @destination_country.setter
    def destination_country(self, value):
        if value and value.strip() != "":
            self._destination_country = value.strip()
        else:
            self._destination_country = "Unknown"

    @property
    def customs_fee(self):
        return self._customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        if value >= 0:
            self._customs_fee = value
        else:
            self._customs_fee = 0

    @property
    def estimated_cost(self):
        return self._delivery_fee + (self._weight * 5) + self._customs_fee

    def print_shipment(self):
        print(f"Tracking Code: {self.tracking_code}")
        print(f"Description: {self.description}")
        print(f"Weight: {self.weight} KG")
        print(f"Delivery Fee: {self.delivery_fee} EGP")
        print(f"Destination Country: {self.destination_country}")
        print(f"Customs Fee: {self.customs_fee} EGP")
        print(f"Destination: {self.destination.get_full_address()}")
        print(f"Estimated Cost: {self.estimated_cost} EGP")


class DeliveryCenter:
    def __init__(self, center_name=""):
        self.center_name = center_name
        self._shipments = [None] * 20

    def __getitem__(self, index):
        if 0 <= index < len(self._shipments):
            return self._shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < len(self._shipments):
            self._shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(len(self._shipments)):
            if self._shipments[i] is None:
                self._shipments[i] = shipment
                return True
        return False

    def remove_shipment(self, tracking_code):
        for i in range(len(self._shipments)):
            s = self._shipments[i]
            if s is not None and s.tracking_code == tracking_code:
                self._shipments[i] = None
                return True
        return False

    def print_all_shipments(self):
        print(f"\nDelivery Center: {self.center_name}")
        for s in self._shipments:
            if s is not None:
                print("---")
                s.print_shipment()


def main():
    center_name = input("Enter Delivery Center Name: ").strip()
    center = DeliveryCenter(center_name)

    # Standard Shipment
    print("\nEnter Standard Shipment Data")
    code1 = input("Tracking Code: ").strip()
    desc1 = input("Description: ").strip()
    w1 = float(input("Weight: "))
    fee1 = float(input("Delivery Fee: "))
    city1 = input("City: ").strip()
    street1 = input("Street: ").strip()
    b1 = int(input("Building Number: "))
    addr1 = DeliveryAddress(city1, street1, b1)
    s1 = StandardShipment(code1, desc1, w1, fee1, addr1)
    if center.add_shipment(s1):
        print("Shipment added successfully.")

    # Express Shipment
    print("\nEnter Express Shipment Data")
    code2 = input("Tracking Code: ").strip()
    desc2 = input("Description: ").strip()
    w2 = float(input("Weight: "))
    fee2 = float(input("Delivery Fee: "))
    extra2 = float(input("Extra Fee: "))
    city2 = input("City: ").strip()
    street2 = input("Street: ").strip()
    b2 = int(input("Building Number: "))
    addr2 = DeliveryAddress(city2, street2, b2)
    s2 = ExpressShipment(code2, desc2, w2, fee2, addr2, extra2)
    if center.add_shipment(s2):
        print("Shipment added successfully.")

    # International Shipment
    print("\nEnter International Shipment Data")
    code3 = input("Tracking Code: ").strip()
    desc3 = input("Description: ").strip()
    w3 = float(input("Weight: "))
    fee3 = float(input("Delivery Fee: "))
    country3 = input("Destination Country: ").strip()
    customs3 = float(input("Customs Fee: "))
    city3 = input("City: ").strip()
    street3 = input("Street: ").strip()
    b3 = int(input("Building Number: "))
    addr3 = DeliveryAddress(city3, street3, b3)
    s3 = InternationalShipment(code3, desc3, w3, fee3, addr3, country3, customs3)
    if center.add_shipment(s3):
        print("Shipment added successfully.")

    # طباعة الكل
    center.print_all_shipments()

    # البحث بكود موجود
    search = input("\nEnter a tracking code to search: ").strip()
    found = None
    for i in range(20):
        item = center[i]
        if item is not None and item.tracking_code == search:
            found = item
            break

    if found is not None:
        print(f"Shipment found: {found.tracking_code} - {found.description}")
    else:
        print("Shipment not found")

    # حذف شحنة وطباعة الباقي
    rem = input("\nEnter a tracking code to remove: ").strip()
    if center.remove_shipment(rem):
        print("Shipment removed.")
    else:
        print("Shipment not found.")

    center.print_all_shipments()


if __name__ == "__main__":
    main()