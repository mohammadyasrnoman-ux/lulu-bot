import requests, time

TOKEN = "8788759865:AAFr3Xxe5vibZXJEVKh1XMVKJKdPSWXUfes"
URL = f"https://api.telegram.org/bot{TOKEN}/"

def api(method, data=None):
    return requests.post(URL + method, data=data).json()

def send(chat_id, text, reply_to=None):
    d = {"chat_id": chat_id, "text": text}
    if reply_to: d["reply_to_message_id"] = reply_to
    return api("sendMessage", d)

def delete_msg(chat_id, msg_id):
    api("deleteMessage", {"chat_id": chat_id, "message_id": msg_id})

def send_audio(chat_id, audio, caption):
    api("sendAudio", {"chat_id": chat_id, "audio": audio, "caption": caption})

print("بوت لولو الحارس شغال")
offset = 0
last_msgs = {}
while True:
    try:
        r = requests.get(URL + "getUpdates", params={"offset": offset, "timeout": 10}).json()
        for u in r.get("result", []):
            offset = u["update_id"] + 1
            if "new_chat_members" in u.get("message", {}):
                msg = u["message"]
                for m in msg["new_chat_members"]:
                    send(msg["chat"]["id"], f"هلا فيك {m.get('first_name')} نورت قروب لولو 🎀✨")
                continue
            msg = u.get("message", {})
            text = msg.get("text", "")
            chat_id = msg.get("chat", {}).get("id")
            user = msg.get("from", {})
            user_id = user.get("id")
            name = user.get("first_name", "صديقي")
            msg_id = msg.get("message_id")
            reply = msg.get("reply_to_message")
            if not text or not chat_id: continue
            if msg["chat"]["type"] in ["group", "supergroup"]:
                if "http://" in text or "https://" in text or "t.me/" in text:
                    if "youtube" not in text and "itunes" not in text:
                        delete_msg(chat_id, msg_id)
                        send(chat_id, f"⚠️ يا {name}، الروابط ممنوعة 🛡️")
                        continue
                key = f"{chat_id}_{user_id}_{text}"
                last_msgs[key] = last_msgs.get(key, 0) + 1
                if last_msgs[key] >= 3:
                    delete_msg(chat_id, msg_id)
                    send(chat_id, f"🚫 يا {name} لا تكرر الرسالة!")
                    last_msgs[key] = 0
                    continue
            if text in ["/رفع", "/رفع مشرف", "/promote", "/ترقية"]:
                if not reply:
                    send(chat_id, "رد على رسالة الشخص اللي تبي ترفعه واكتب /رفع", reply_to=msg_id)
                    continue
                target_id = reply["from"]["id"]
                target_name = reply["from"].get("first_name", "العضو")
                res = api("promoteChatMember", {"chat_id": chat_id, "user_id": target_id, "can_change_info": True, "can_delete_messages": True, "can_invite_users": True, "can_restrict_members": True, "can_pin_messages": True, "can_promote_members": False})
                if res.get("ok"):
                    send(chat_id, f"🎉 مبروك {target_name} صرت مشرف 👑✨")
                else:
                    send(chat_id, "ما قدرت ارفعه 😥 تأكد اني انا مشرف")
            elif text in ["/تنزيل", "/تنزيل مشرف", "/demote"]:
                if not reply:
                    send(chat_id, "رد على رسالة المشرف واكتب /تنزيل", reply_to=msg_id)
                    continue
                target_id = reply["from"]["id"]
                target_name = reply["from"].get("first_name", "العضو")
                res = api("promoteChatMember", {"chat_id": chat_id, "user_id": target_id, "can_change_info": False, "can_delete_messages": False, "can_invite_users": False, "can_restrict_members": False, "can_pin_messages": False, "can_promote_members": False})
                if res.get("ok"):
                    send(chat_id, f"تم تنزيل {target_name} من الإشراف ✅")
                else:
                    send(chat_id, "ما قدرت انزله")
            elif text.startswith("/start"):
                send(chat_id, "هلا فيك في بوت لولو 🎀🛡️\n/song + اغنية\n/همس + رسالة\nرد على شخص واكتب /رفع لترفيعه مشرف")
            elif text.startswith("/song"):
                q = text.replace("/song", "").strip()
                if not q:
                    send(chat_id, "اكتب اسم الاغنية\nمثال: /song عمرو دياب"); continue
                send(chat_id, f"جاري البحث عن: {q}... 🔍")
                s = requests.get(f"https://itunes.apple.com/search?term={q}&media=music&limit=3&country=SA").json()
                if s["resultCount"] == 0:
                    send(chat_id, "ما لقيت الاغنية"); continue
                for song in s["results"]:
                    send(chat_id, f"🎵 {song['trackName']}\n👤 {song['artistName']}")
                    send_audio(chat_id, song['previewUrl'], song['trackName'])
            elif text.startswith("/همس"):
                whisper_text = text.replace("/همس", "").strip()
                if not whisper_text:
                    send(chat_id, "مثال: /همس احبكم"); continue
                delete_msg(chat_id, msg_id)
                send(chat_id, f"🤫 همسة سرية من {name}:\n{whisper_text}")
            elif text.lower() in ["هلا", "سلام", "هاي"]:
                send(chat_id, f"هلاااا {name} 🎀 نورت!", reply_to=msg_id)
            elif text.startswith("لولو") or text.startswith("يا لولو"):
                q = text.replace("لولو", "").strip()
                if "كيفك" in q:
                    send(chat_id, "انا تمام 😍 وانت كيفك؟", reply_to=msg_id)
                elif "من انت" in q:
                    send(chat_id, "انا لولو 🎀 اغني واهمس واحمي القروب وارفع مشرفين!", reply_to=msg_id)
                else:
                    send(chat_id, f"سمعتك يا {name} 👀 اكتب /song للاغاني", reply_to=msg_id)
    except Exception as e:
        print(e); time.sleep(2)
