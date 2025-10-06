from flask import Flask, request
import requests, os

app = Flask(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
SECRET_TOKEN = os.environ.get("SECRET_TOKEN")
TELEGRAM_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

@app.route("/", methods=["GET"])
def home():
    return "Dropper bot is alive!", 200

@app.route("/webhook", methods=["POST"])
def webhook():
    if request.headers.get("X-Telegram-Bot-Api-Secret-Token") != SECRET_TOKEN:
        return "Forbidden", 403

    update = request.get_json()
    message = update.get("message", {})
    chat_id = message.get("chat", {}).get("id")
    text = message.get("text", "")

    if text.startswith("/start"):
        send_message(chat_id, "🎮 سلام! خوش اومدی به Dropper!\nبرای شروع بفرست /drop")
    elif text.startswith("/drop"):
        send_message(chat_id, "💎 انداختی! یه امتیاز گرفتی 🎯")

    return "ok", 200

def send_message(chat_id, text):
    url = f"{TELEGRAM_URL}/sendMessage"
    requests.post(url, json={"chat_id": chat_id, "text": text})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
