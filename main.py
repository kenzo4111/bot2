from flask import Flask, request
import telebot
import requests
import os


TOKEN = "7359713313:AAGbK1Bj_k1dRt259fRkUM0fn4g_Gau79_8"
bot = telebot.TeleBot(TOKEN)


app = Flask(__name__)


# Instagram video yuklab beruvchi API
API_URL = "https://api.sssinstagram.com/api/instagram?url="


@app.route("/" + TOKEN, methods=["POST"])
def getMessage():
json_str = request.get_data().decode("UTF-8")
update = telebot.types.Update.de_json(json_str)
bot.process_new_updates([update])
return "", 200


@app.route("/")
def webhook():
return "Bot ishga tushdi", 200


# --- Bot handler ---
@bot.message_handler(func=lambda msg: True)
def download_video(message):
url = message.text.strip()


if "instagram.com" not in url:
bot.reply_to(message, "Instagram link yuboring ✨")
return


bot.reply_to(message, "⏳ Video yuklanmoqda, kuting...")


try:
response = requests.get(API_URL + url).json()


if not response.get("error"):
video_url = response["data"][0]["url"]


video_data = requests.get(video_url).content
video_name = "video.mp4"


with open(video_name, "wb") as file:
file.write(video_data)


bot.send_video(message.chat.id, open(video_name, "rb"))
os.remove(video_name)
else:
bot.reply_to(message, "❌ Video yuklab bo'lmadi. Boshqa link yuboring.")


except Exception as e:
bot.reply_to(message, "⚠️ Xatolik yuz berdi.")
print(e)




if __name__ == "__main__":
bot.remove_webhook()
WEBHOOK_URL = "https://YOUR-RENDER-APP-NAME.onrender.com/" + TOKEN
bot.set_webhook(url=WEBHOOK_URL)
app.run(host="0.0.0.0", port=5000)