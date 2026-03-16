from abc import ABC, abstractmethod


class StationAsset(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_revenue(self):
        pass

    def __str__(self):
        return self.name


class FuelDispenser(StationAsset):
    def __init__(self, name, litres_sold, price_per_litre):
        super().__init__(name)
        self.litres_sold = litres_sold
        self.price_per_litre = price_per_litre

    def calculate_revenue(self):
        return self.litres_sold * self.price_per_litre


class CarWash(StationAsset):
    def __init__(self, name, customers, price_per_wash):
        super().__init__(name)
        self.customers = customers
        self.price_per_wash = price_per_wash

    def calculate_revenue(self):
        return self.customers * self.price_per_wash
