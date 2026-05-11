from src.services.validation_service import ValidationService
from src.services.db_service import DBService
from src.services.email_service import EmailService
from src.utils.password_gen import generate_password
from src.models.user import User

class RegistrationFacade:
    def __init__(self, db_service: DBService):
        self.db = db_service
        self.validator = ValidationService(self.db)
        self.emailer = EmailService()

    def register_client(self, email, phone, first_name, last_name):
        if not self.validator.is_valid_email(email):
            return False, "Некоректний email або такий користувач вже існує."
        
        password = generate_password()
        
        new_user = User(email, password, phone, first_name, last_name)
        self.db.save_user(new_user.to_dict())
        
        subject = "Успішна реєстрація в Bicycle Shop"
        body = f"Вітаємо, {first_name}!\nВаш логін: {email}\nВаш пароль: {password}"
        self.emailer.send_email(email, subject, body)
        
        return True, "Реєстрація успішна! Ваш згенерований пароль надіслано на пошту."