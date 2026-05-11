import re

class ValidationService:
    def __init__(self, db_service):
        self.db = db_service

    def is_valid_email(self, email):
        regex = r'^\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        if not re.match(regex, email):
            return False
        if self.db.get_user_by_email(email):
            return False # Користувач вже існує
        return True