import csv
from typing import Iterable, Any


def export_vehicle_data(filename: str, vehicles: Iterable[Any]) -> str:
    """Export vehicle data to a CSV file.

    Each vehicle is expected to have: brand, model, year, get_owner().
    EV instances may also have: battery_capacity.
    """

    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Brand", "Model", "Year", "Owner", "Battery capacity"])

        for v in vehicles:
            owner = v.get_owner()
            if owner is None:
                owner = "No owner assigned"

            battery_capacity = getattr(v, "battery_capacity", "N/A")
            writer.writerow([v.brand, v.model, v.year, owner, battery_capacity])

    return f"Vehicle data exported to {filename} successfully"

