class VehicleError(Exception):
    """
    Base exception class for all vehicle-related errors.
    """
    def __init__(self, message):
        super().__init__(message)


class OwnerAlreadyExistsError(VehicleError):
    """
    Raised when trying to assign an owner to a vehicle
    that already has an owner.
    """
    def __init__(self, message="Owner already exists"):
        super().__init__(message)


class InvalidBatteryError(VehicleError):
    """
    Raised when the battery capacity is invalid.
    """
    def __init__(self, message="Invalid battery capacity"):
        super().__init__(message)