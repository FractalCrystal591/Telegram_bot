import os

from dotenv import load_dotenv, find_dotenv
from pydantic import SecretStr, StrictStr
from pydantic_settings import BaseSettings


if not find_dotenv():
    exit("Переменные окружения не загружены, т.к. отсутствует файл .env")
else:
    load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
DEFAULT_COMMANDS = (
    ("start", "Запустить бота"),
    ("help", "Вывести справку"),
)

CUSTOM_COMMANDS = (
    ("custom_user", "Получить произвольного пользователя"),
    ("random_user", "Получить случайного пользователя"),
    ("random_joke", "Получить случайную шутку"),
    ("users_by_date", "Получить пользователя по дате"),
    ("jokes_by_date", "Получить шутку по дате"),
)

class SiteSettings(BaseSettings):
    api_key: SecretStr = os.getenv("SITE_API", None)
    host_api: StrictStr = os.getenv("HOST_API", None)
