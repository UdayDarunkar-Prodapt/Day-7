
from exception import OwnerAlreadyExistsError
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.__owner = None

    def start_engine(self):
        print(f"The engine of the {self.brand} {self.model} is starting.")

    def show_info(self):
        print(f"Car Info: {self.year} {self.brand} {self.model}")

    def set_owner(self, owner):
        if self.__owner is None:
            self.__owner = owner
        else:
            # print(f"The car already has an owner: {self.__owner}")
            raise OwnerAlreadyExistsError()
    def get_owner(self):
        return self.__owner