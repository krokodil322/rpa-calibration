from datetime import datetime


class Logger:
    def _print(self, level: str, message: str):
        now = datetime.now().strftime("%d-%m-%y %H:%M")
        print(f"{level} {now} {message}")

    def log(self, message: str):
        self._print("SUCCESS", message)

    def warning(self, message: str):
        self._print("WARNING", message)

    def failure(self, message: str):
        self._print("FAILURE", message)


if __name__ == "__main__":
    logger = Logger()
    logger.log("Подключение к базе данных установлено")
    logger.warning("Высокая загрузка процессора")
    logger.failure("Ошибка записи файла")
