from flask import Blueprint, render_template
from src.services.db_service import DBService

main_bp = Blueprint('main', __name__)
db = DBService()

@main_bp.route('/')
def index():
    bikes = db.get_all_bikes()
    regular_bikes = [b for b in bikes if b['type'] == 'regular']
    electric_bikes = [b for b in bikes if b['type'] == 'electric']
    return render_template('index.html', regular=regular_bikes, electric=electric_bikes)