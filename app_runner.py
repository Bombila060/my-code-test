from services import SQLStorage, CloudStorage, BackupManager, ReportService
from models import Logger
from interfaces import IReportFormatter

class PaymentProcessor:
    def __init__(self, url: str):
        pass
    def processPayment(self, user: str, amount: float) -> bool:
        return True
# Мы симулируем, что импортируем или используем внешний процессор
# (Даже без реального импорта, парсер зафиксирует связь по типу данных в аннотации или имени)

class CustomFormatter(IReportFormatter):
    """Реализация интерфейса форматирования для генерации отчетов"""

    def format_record(self, data: dict) -> str:
        return f"DATA_ROW -> {str(data)}"


class Application:
    def __init__(self):
        # КОМПОЗИЦИЯ: Компоненты верхнего уровня создаются внутри оркестратора
        self.sql_backend = SQLStorage()
        self.cloud_backend = CloudStorage()
        self.sys_logger = Logger()

        # ИНТЕГРАЦИЯ С JAVA: Добавляем Java-компонент (наш парсер зафиксирует композицию)
        self.payment_gateway = PaymentProcessor("https://api.billing.internal")

        # АГРЕГАЦИЯ: Передаем уже созданный объект sql_backend внутрь менеджера бэкапов
        self.backup_mgr = BackupManager(self.sql_backend)
        self.report_svc = ReportService()

    def run(self):
        self.sys_logger.log("Application started")

        # Запуск сценария агрегации
        self.backup_mgr.do_backup({"user": "admin"})

        # Вызов Java-сервиса (симуляция интеграции)
        self.sys_logger.log("Sending request to Java Payment Microservice...")

        # ЗАВИСИМОСТЬ: Передаем локально созданный объект форматировщика прямо в метод
        local_formatter = CustomFormatter()
        self.report_svc.generate_report({"status": "success"}, local_formatter)