from pymongo import MongoClient
from bson.objectid import ObjectId
from config.settings import MONGO_URI, DB_NAME

class DBService:
    def __init__(self):
        self.client = MongoClient(MONGO_URI)
        self.db = self.client[DB_NAME]

    def get_all_bikes(self):
        return list(self.db.bikes.find())

    def get_bike_by_id(self, bike_id):
        return self.db.bikes.find_one({"_id": ObjectId(bike_id)})

    def get_user_by_email(self, email):
        return self.db.users.find_one({"email": email})

    def save_user(self, user_dict):
        self.db.users.insert_one(user_dict)

    def save_order(self, order_dict):
        self.db.orders.insert_one(order_dict)

    def get_user_orders(self, email):
        return list(self.db.orders.find({"user_email": email}))