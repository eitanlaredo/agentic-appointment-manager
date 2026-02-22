import os
import requests
import anthropic
from flask import Flask, request
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_API = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}"

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def send_message(chat_id, text):
    url = f"{TELEGRAM_API}/sendMessage"
    requests.post(url, json={"chat_id": chat_id, "text": text})

def ask_llm(message):
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=300,
        system="You are a helpful appointment manager. When a user tells you about an appointment, confirm what you understood. When they ask about their schedule, answer based on what you know.",
        messages=[{"role": "user", "content": message}]
    )
    return response.content[0].text

@app.route("/telegram", methods=["POST"])
def telegram_webhook():
    data = request.get_json()

    if "message" in data and "text" in data["message"]:
        chat_id = data["message"]["chat"]["id"]
        incoming_msg = data["message"]["text"]
        sender = data["message"]["from"].get("first_name", "Unknown")

        print(f"Message from {sender}: {incoming_msg}")

        reply = ask_llm(incoming_msg)
        send_message(chat_id, reply)

    return "ok", 200

if __name__ == "__main__":
    app.run(debug=True, port=5001)