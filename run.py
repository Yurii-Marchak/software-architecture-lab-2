from flask import Flask
from src.controllers.main_controller import main_bp
from src.controllers.user_controller import user_bp
from src.controllers.order_controller import order_bp

# Ініціалізація додатку. Вказуємо Flask, де шукати HTML шаблони
app = Flask(__name__, template_folder='src/views')

# Реєстрація Blueprint'ів (Контролерів)
app.register_blueprint(main_bp)
app.register_blueprint(user_bp)
app.register_blueprint(order_bp)

if __name__ == '__main__':
    app.run(debug=True)