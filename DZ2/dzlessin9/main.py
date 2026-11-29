# Домашнее задание 9
# Регистрация пользователя с логированием и датой повторной регистрации

import logging
from datetime import datetime, timedelta

logger = logging.getLogger("user_logger")
logger.setLevel(logging.INFO)

fileHandler = logging.FileHandler("users.log", encoding="utf-8")
fileHandler.setLevel(logging.INFO)

formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s", "%Y-%m-%d %H:%M:%S")
fileHandler.setFormatter(formatter)

logger.addHandler(fileHandler)


def register_user(username: str) -> datetime:
    if not username or not username.isalpha():
        logger.error("Ошибка имя пользователя не предоставлено")
        print("Ошибка имя пользователя не предоставлено или некорректно")
        return None

    logger.info(f"Пользователь :  {username} успешно зарегистрирован")
    next_registration = datetime.today() + timedelta(days=7)
    return next_registration


next_date = register_user("Андрей")
print(f"Дата повторной регистрации : {next_date.strftime('%Y-%m-%d')} ")

register_user("")
