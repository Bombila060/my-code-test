from interfaces import IDataStorage, IReportFormatter
from models import Database

class SQLStorage(IDataStorage):
    def __init__(self):
        # КОМПОЗИЦИЯ: SQLStorage жестко создает внутри и контролирует жизненный цикл Database
        self.db = Database()

    def save(self, data: dict) -> bool:
        self.db.connect()
        print("Saving to SQL")
        return True


class CloudStorage(IDataStorage):
    def save(self, data: dict) -> bool:
        print("Saving to Cloud")
        return True


class AdvancedCloudStorage(CloudStorage):
    # НАСЛЕДОВАНИЕ: Наследует методы и расширяет базовый класс CloudStorage
    def __init__(self, bucket_name: str):
        self.bucket_name = bucket_name

    def backup(self):
        print(f"Backup bucket {self.bucket_name}")


class BackupManager:
    """Новый класс для демонстрации АГРЕГАЦИИ"""
    def __init__(self, storage: IDataStorage):
        # АГРЕГАЦИЯ: Ссылка на хранилище передается извне.
        # Если BackupManager будет уничтожен, сам объект хранилища (storage) останется жить в системе.
        self.current_storage = storage

    def do_backup(self, data: dict):
        self.current_storage.save(data)


class ReportService:
    """Новый класс для демонстрации ЗАВИСИМОСТИ"""
    def generate_report(self, data: dict, formatter: IReportFormatter):
        # ЗАВИСИМОСТЬ: ReportService временно использует formatter как аргумент метода.
        # Он не сохраняет его в self и зависит от него только на время выполнения этой функции.
        formatted_text = formatter.format_record(data)
        print(f"Report generated: {formatted_text}")