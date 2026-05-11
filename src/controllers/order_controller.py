from flask import Blueprint, request, jsonify
import uuid
from src.services.db_service import DBService
from src.patterns.builder import OrderDirector, RegularBikeBuilder, ElectricBikeBuilder
from src.models.order import Order

order_bp = Blueprint('order', __name__)
db = DBService()
director = OrderDirector()

@order_bp.route('/order', methods=['POST'])
def make_order():
    data = request.json
    email = data['email']
    password = data['password']
    bike_id = data['bike_id']
    quantity = data.get('quantity', 1)

    user = db.get_user_by_email(email)
    if not user or user['password'] != password:
        return jsonify({"success": False, "message": "Користувача не знайдено або невірний пароль."})

    bike_data = db.get_bike_by_id(bike_id)
    if not bike_data:
        return jsonify({"success": False, "message": "Велосипед не знайдено."})

    builder = ElectricBikeBuilder() if bike_data['type'] == 'electric' else RegularBikeBuilder()
    bike_product = director.create_bike_order(builder, bike_data)

    order_id = str(uuid.uuid4())
    new_order = Order(order_id, email, bike_product.to_dict(), quantity)
    db.save_order(new_order.to_dict())

    return jsonify({"success": True, "message": f"Замовлення {order_id} успішно створено!"})