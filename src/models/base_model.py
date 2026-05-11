from abc import ABC, abstractmethod

class BaseModel(ABC):
    @abstractmethod
    def to_dict(self):
        """Перетворює об'єкт моделі у словник для збереження в БД або відправки клієнту"""
        pass