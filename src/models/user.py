from src.models.base_model import BaseModel

class User(BaseModel):
    def __init__(self, email, password, phone, first_name, last_name):
        self.email = email
        self.password = password
        self.phone = phone
        self.first_name = first_name
        self.last_name = last_name

    def to_dict(self):
        return {
            "email": self.email,
            "password": self.password,
            "phone": self.phone,
            "first_name": self.first_name,
            "last_name": self.last_name
        }