import os
from dotenv import load_dotenv

load_dotenv()

# Telethon Configuration
API_ID = int(os.getenv('API_ID', '0'))
API_HASH = os.getenv('API_HASH', '')
BOT_TOKEN = os.getenv('BOT_TOKEN', '')
PHONE_NUMBER = os.getenv('PHONE_NUMBER', '')

# Database Configuration
DATABASE_PATH = os.getenv('DATABASE_PATH', 'data/bot.db')

# API Configuration
SAWERIA_API_URL = os.getenv('SAWERIA_API_URL', 'https://api.saweria.co')
SHOPEE_API_URL = os.getenv('SHOPEE_API_URL', 'https://shopee.co.id')

# Bot Configuration
BOT_USERNAME = os.getenv('BOT_USERNAME', 'lixy_rpa_bot')
BOT_PREFIX = os.getenv('BOT_PREFIX', '/')
ADMIN_ID = int(os.getenv('ADMIN_ID', '0'))

# Feature Flags
ENABLE_DEPOSIT = os.getenv('ENABLE_DEPOSIT', 'true').lower() == 'true'
ENABLE_CLAIM = os.getenv('ENABLE_CLAIM', 'true').lower() == 'true'
ENABLE_TOKEN = os.getenv('ENABLE_TOKEN', 'true').lower() == 'true'
ENABLE_CHECKOUT = os.getenv('ENABLE_CHECKOUT', 'true').lower() == 'true'

# Logging Configuration
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = os.getenv('LOG_FILE', 'logs/bot.log')
