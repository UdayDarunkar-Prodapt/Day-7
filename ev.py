from car import Car
from exception import InvalidBatteryError

class EV(Car):

    def __init__(self, brand, model, year, battery_capacity):
        # Calling parent class constructor
        super().__init__(brand, model, year)
        if battery_capacity<=0:
            raise InvalidBatteryError(battery_capacity)

        self.battery_capacity = battery_capacity

    # Method overriding (Polymorphism)
    def start_engine(self):
        print(
            f"The electric engine of the {self.brand} {self.model} "
            "is starting silently."
        )

    def charge_battery(self):
        print(
            f"The battery of the {self.brand} {self.model} "
            f"is charging. Capacity: {self.battery_capacity} kWh"
        )