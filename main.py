from car import Car
from ev import EV
from report_export import export_vehicle_data

# Creating Car objects
car1 = Car("Toyota", "Camry", 2020)
car2 = Car("Honda", "Civic", 2019)

# Creating EV object (battery capacity must be > 0)
ev1 = EV("Tesla", "Model 3", 2021, 75)

print("----- CAR DETAILS -----")
car1.start_engine()
car1.show_info()

car1.set_owner("Uday")
print("Owner:", car1.get_owner())

print("\n----- ELECTRIC VEHICLE DETAILS -----")
ev1.start_engine()
ev1.show_info()
ev1.charge_battery()

print("\n----- POLYMORPHISM EXAMPLE -----")

vehicles = [car1, car2, ev1]
export_vehicle_data("report.csv", vehicles)
print("\nCSV report generated: report.csv")

