from threading import Thread
from flask import Flask
import telebot
from telebot import types
import os

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is running!"

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)
users = {}

def get_user(user_id):
    if user_id not in users:
        users[user_id] = {"balance": 0}
    return users[user_id]

@bot.message_handler(commands=['start'])
def start(message):
    user = get_user(message.from_user.id)
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("📋 Task", callback_data="task"),
        types.InlineKeyboardButton("💰 Balance", callback_data="balance"),
        types.InlineKeyboardButton("👥 Invite - 20 Tk", callback_data="invite"),
        types.InlineKeyboardButton("💸 Withdraw", callback_data="withdraw")
    )
    bot.send_message(message.chat.id,
        f"👑 Welcome to Earning Bot BD! 👑\n\n"
        f"আসসালামু আলাইকুম {message.from_user.first_name}!\n\n"
        f"💰 প্রতিদিন সহজ Task করে ইনকাম করো!\n"
        f"📋 Task করো\n💰 Balance দেখো\n💸 500 টাকা হলেই Withdraw করো\n\n"
        f"নিচে Task বাটনে চাপ দিয়ে শুরু করো!",
        reply_markup=markup)

@bot.message_handler(commands=['balance'])
def balance_cmd(message):
    user = get_user(message.from_user.id)
    bot.send_message(message.chat.id, f"💰 তোমার ব্যালেন্স: {user['balance']} টাকা")

@bot.message_handler(commands=['task'])
def task_cmd(message):
    send_task(message.chat.id)

def send_task(chat_id):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("1️⃣ ইউটিউব ভিডিও - ৫ টাকা", url="https://youtube.com/shorts/nNi0YXENQTM?si=6U2-ic2XjrSPwjce"))
    markup.add(types.InlineKeyboardButton("2️⃣ Subscribe - ৫ টাকা", url="https://youtube.com/@aiou01"))
    markup.add(types.InlineKeyboardButton("3️⃣ চ্যানেল Join - ৫ টাকা", url="https://t.me/MobarakMetaBossGroup"))
    markup.add(types.InlineKeyboardButton("✅ Task শেষ - Screenshot পাঠান", callback_data="done"))
    bot.send_message(chat_id,
        "📋 আজকের Task গুলো\n\n"
        "1️⃣ ইউটিউব ভিডিও দেখুন - ৫ টাকা\n"
        "2️⃣ ইউটিউব Subscribe - ৫ টাকা\n"
        "3️⃣ টেলিগ্রাম চ্যানেল Join - ৫ টাকা\n"
        "4️⃣ বন্ধুকে Invite - ২০ টাকা\n\n"
        "✅ Task শেষ হলে Screenshot পাঠান",
        reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == "task":
        send_task(call.message.chat.id)
    elif call.data == "balance":
        user = get_user(call.from_user.id)
        bot.send_message(call.message.chat.id, f"💰 তোমার ব্যালেন্স: {user['balance']} টাকা")
    elif call.data == "invite":
        bot.send_message(call.message.chat.id, "👥 Invite - ২০ টাকা\n\nতোমার Invite লিংক:\nhttps://t.me/EarningBotBD_Bot?start=" + str(call.from_user.id))
    elif call.data == "withdraw":
        user = get_user(call.from_user.id)
        if user["balance"] >= 500:
            bot.send_message(call.message.chat.id, "💸 Withdraw Request নেওয়া হয়েছে! Admin কে জানাও।")
        else:
            bot.send_message(call.message.chat.id, f"❌ ৫০০ টাকা লাগবে। তোমার আছে {user['balance']} টাকা")
    elif call.data == "done":
        bot.send_message(call.message.chat.id, "✅ Screenshot পাঠাও, Admin চেক করে Balance যোগ করে দিবে।")

@bot.message_handler(commands=['withdraw'])
def withdraw_cmd(message):
    user = get_user(message.from_user.id)
    if user["balance"] >= 500:
        bot.send_message(message.chat.id, "💸 Withdraw Request নেওয়া হয়েছে!")
    else:
        bot.send_message(message.chat.id, f"❌ ৫০০ টাকা লাগবে। তোমার আছে {user['balance']} টাকা")

def run_bot():
    bot.infinity_polling()

if __name__ == "__main__":
    Thread(target=run_bot).start()
    app.run(host="0.0.0.0", port=10000)
