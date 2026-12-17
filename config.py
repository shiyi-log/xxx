import os
# config.py

# Telegram 配置
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")  # 替换为您的 Telegram Bot Token
TELEGRAM_CHAT_ID = '21989077'  # 替换为您的 Telegram 用户 ID

# Tronscan API 配置
TRON_API_KEY = os.getenv("TRON_API_KEY", "")  # 替换为您的 Tronscan API Key
