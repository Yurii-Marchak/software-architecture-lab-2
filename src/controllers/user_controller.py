from flask import Blueprint, request, jsonify
from src.services.db_service import DBService
from src.patterns.facade import RegistrationFacade

user_bp = Blueprint('user', __name__)
db = DBService()
facade = RegistrationFacade(db)

@user_bp.route('/register', methods=['POST'])
def register():
    data = request.json
    success, message = facade.register_client(
        data['email'], data['phone'], data['first_name'], data['last_name']
    )
    return jsonify({"success": success, "message": message})

@user_bp.route('/my_orders', methods=['POST'])
def my_orders():
    data = request.json
    user = db.get_user_by_email(data['email'])
    
    if user and user['password'] == data['password']:
        orders = db.get_user_orders(data['email'])
        for o in orders: 
            o['_id'] = str(o['_id']) 
            if 'bike_details' in o and 'bike_id' in o['bike_details']:
                o['bike_details']['bike_id'] = str(o['bike_details']['bike_id'])
                
        return jsonify({"success": True, "orders": orders})
    return jsonify({"success": False, "message": "Невірний email або пароль."})