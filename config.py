import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
FUNPAY_TOKEN = os.getenv('FUNPAY_TOKEN')

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не установлен в .env файле")