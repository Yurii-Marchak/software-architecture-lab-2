from abc import ABC, abstractmethod
from src.models.bike import ElectricBikeProduct, RegularBikeProduct

class BikeBuilder(ABC):
    @abstractmethod
    def reset(self, bike_data): pass
    
    @abstractmethod
    def build_frame(self): pass
    
    @abstractmethod
    def build_extras(self): pass

    @abstractmethod
    def get_result(self): pass

class RegularBikeBuilder(BikeBuilder):
    def __init__(self):
        self.bike = None
        self.bike_data = None

    def reset(self, bike_data):
        self.bike_data = bike_data
        self.bike = RegularBikeProduct(bike_data['_id'], bike_data['name'], bike_data['price'])

    def build_frame(self):
        self.bike.add_feature(f"Рама: {self.bike_data.get('specs')}")

    def build_extras(self):
        self.bike.add_feature("Стандартні педалі")

    def get_result(self):
        return self.bike

class ElectricBikeBuilder(BikeBuilder):
    def __init__(self):
        self.bike = None
        self.bike_data = None

    def reset(self, bike_data):
        self.bike_data = bike_data
        self.bike = ElectricBikeProduct(bike_data['_id'], bike_data['name'], bike_data['price'])

    def build_frame(self):
        self.bike.add_feature(f"Посилена рама. Батарея: {self.bike_data.get('battery')}")

    def build_extras(self):
        self.bike.add_feature(f"Електромотор. Запас ходу: {self.bike_data.get('range')}")

    def get_result(self):
        return self.bike

class OrderDirector:
    def create_bike_order(self, builder: BikeBuilder, bike_data: dict):
        builder.reset(bike_data)
        builder.build_frame()
        builder.build_extras()
        return builder.get_result()