from pymongo import MongoClient
from config.settings import MONGO_URI, DB_NAME

def setup_database():
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    
    # Очищення колекцій перед наповненням
    db.bikes.drop()
    db.users.drop()
    db.orders.drop()

    bikes_data = [
        # Звичайні велосипеди
        {"name": "Mountain Explorer", "type": "regular", "price": 500, "specs": "21 швидкостей, алюмінієва рама"},
        {"name": "City Cruiser", "type": "regular", "price": 300, "specs": "Комфортне сідло, багажник"},
        {"name": "Road Speedster", "type": "regular", "price": 750, "specs": "Карбонова вилка, 18 швидкостей"},
        {"name": "BMX Jumper", "type": "regular", "price": 250, "specs": "Сталева рама, пеги"},
        {"name": "Gravel Master", "type": "regular", "price": 850, "specs": "Дискові гальма, широкі покришки"},
        
        # Електровелосипеди
        {"name": "EcoVolt City", "type": "electric", "price": 1200, "battery": "36V 10Ah", "range": "40 km"},
        {"name": "E-Mountain Beast", "type": "electric", "price": 2000, "battery": "48V 15Ah", "range": "70 km"},
        {"name": "Commuter Pro E", "type": "electric", "price": 1500, "battery": "36V 12Ah", "range": "50 km"},
        {"name": "Foldable E-Bike", "type": "electric", "price": 900, "battery": "24V 8Ah", "range": "25 km"},
        {"name": "Speedster E-Road", "type": "electric", "price": 2500, "battery": "48V 20Ah", "range": "100 km"}
    ]

    db.bikes.insert_many(bikes_data)
    print("Базу даних успішно ініціалізовано. Додано 10 велосипедів.")

if __name__ == "__main__":
    setup_database()
