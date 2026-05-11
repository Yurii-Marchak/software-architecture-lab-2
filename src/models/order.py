from src.models.base_model import BaseModel

class Order(BaseModel):
    def __init__(self, order_id, user_email, bike_details, quantity):
        self.order_id = order_id
        self.user_email = user_email
        self.bike_details = bike_details
        self.quantity = quantity

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "user_email": self.user_email,
            "bike_details": self.bike_details,
            "quantity": self.quantity
        }