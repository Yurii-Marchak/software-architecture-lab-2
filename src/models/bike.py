from src.models.base_model import BaseModel

class Product(BaseModel):
    def __init__(self, bike_id, name, price):
        self.bike_id = bike_id
        self.name = name
        self.price = price
        self.features = []

    def add_feature(self, feature):
        self.features.append(feature)

    def to_dict(self):
        return {
            "bike_id": str(self.bike_id), # Уникаємо помилки серіалізації ObjectId
            "name": self.name,
            "price": self.price,
            "features": self.features
        }

class ElectricBikeProduct(Product):
    pass

class RegularBikeProduct(Product):
    pass