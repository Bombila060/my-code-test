class Logger:
    log_format: str = "[%(asctime)s] %(message)s"

    def log(self, message: str):
        print(f"Log: {message}")


class Database:
    connection_string: str = "sqlite:///main.db"
    is_connected: bool = False

    def __init__(self):
        # КОМПОЗИЦИЯ: Экземпляр Logger рождается и умирает вместе с Database
        self.logger = Logger()

    def connect(self):
        self.is_connected = True