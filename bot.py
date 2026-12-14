import requests, time, random

TOKEN = 8788759865:AAFr3Xxe5vibZXJEVKh1XMVKJKdPSWXUfes"
URL = f"https://api.telegram.org/bot{TOKEN}/"
URL = f"https://api.telegram.org/bot{TOKEN}/"

def api(m, d=None):
    return requests.post(URL + m, data=d).json()

def send(chat_id, text, reply_to=None):
    d = {"chat_id": chat_id, "text": text}
    if reply_to: d["reply_to_message_id"] = reply_to
    return api("sendMessage", d)

offset = None
while True:
    try:
        d = {"timeout": 30}
        if offset: d["offset"] = offset
        ups = api("getUpdates", d).get("result", [])
        for u in ups:
            offset = u["update_id"] + 1
            msg = u.get("message")
            if not msg: continue
            chat_id = msg["chat"]["id"]
            text = msg.get("text", "")
            mid = msg["message_id"]
            if text == "/start":
                send(chat_id, "هلا فيك في بوت لولو 💖", mid)
            else:
                send(chat_id, "هلا والله 😍 لولو هنا 💖", mid)
    except Exception as e:
        print(e)
        time.sleep(3)
