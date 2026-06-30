import os

from dotenv import load_dotenv

load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")
DATABASE_URL = os.getenv("DATABASE_URL")


if not BOT_TOKEN:
    raise ValueError("Не найден BOT_TOKEN в .env")

if not DATABASE_URL:
    raise ValueError("Не найден DATABASE_URL в .env")
