from abc import ABC, abstractmethod

class IDataStorage(ABC):
    @abstractmethod
    def save(self, data: dict) -> bool:
        pass

class IReportFormatter(ABC):
    """Дополнительный контракт для демонстрации зависимостей"""
    @abstractmethod
    def format_record(self, data: dict) -> str:
        pass