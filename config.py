import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', 'YOUR_BOT_TOKEN_HERE')

# Medical AI Configuration
MEDICAL_AI_API_KEY = os.getenv('MEDICAL_AI_API_KEY', '')  # Optional: for external medical AI services

# Database Configuration
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///medical_bot.db')

# Logging Configuration
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
