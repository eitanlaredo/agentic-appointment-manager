import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
tunnel_url = input("Paste your tunnel URL: ")

print(f"\n\n\n\n\nhttps://api.telegram.org/bot{TELEGRAM_TOKEN}/setWebhook?url={tunnel_url}/telegram\n\n\n\n")