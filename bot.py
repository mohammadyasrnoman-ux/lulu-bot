import os
import time
import requests
TOKEN = os.environ.get("BOT_TOKEN")
BASE = f"https://api.telegram.org/bot{TOKEN}"
def api(method, data=None):
    return requests.post(f"{BASE}/{method}", json=data, timeout=30).json()
def main():
    offset = 0
    print("Lulu is running...")
    while True:
        try:
            res = api("getUpdates", {"offset": offset, "timeout": 30})
            for u in res.get("result", []):
                offset = u["update_id"] + 1
                msg = u.get("message")
                if not msg:
                    continue
                chat_id = msg["chat"]["id"]
                text = msg.get("text", "")
                if text == "/start":
                    api("sendMessage", {"chat_id": chat_id, "text": "هلا فيك في لولو"})
                elif text == "/help":
                    api("sendMessage", {"chat_id": chat_id, "text": "الاوامر: /start /help"})
                else:
                    api("sendMessage", {"chat_id": chat_id, "text": f"وصلتني: {text}"})
        except Exception as e:
            print("Error:", e)
            time.sleep(2)
if __name__ == "__main__":
    main()
