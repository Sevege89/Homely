import os

from dotenv import load_dotenv

load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")
DATABASE_URL = os.getenv("DATABASE_URL")
WEB_APP_URL = os.getenv("WEB_APP_URL")

ADMIN_IDS = [
    int(admin_id)
    for admin_id in os.getenv("ADMIN_IDS", "").split(",")
    if admin_id.strip()
]


if not BOT_TOKEN:
    raise ValueError("Не найден BOT_TOKEN в .env")

if not DATABASE_URL:
    raise ValueError("Не найден DATABASE_URL в .env")

if not WEB_APP_URL:
    raise ValueError("Не найден WEB_APP_URL в .env")

if not WEB_APP_URL.startswith("https://"):
    raise ValueError(
        "WEB_APP_URL должен начинаться с https://"
    )