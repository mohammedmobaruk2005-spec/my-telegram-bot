from threading import Thread
from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is Running!"
def run_web():
    import os
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
Thread(target=run_web, daemon=True).start()
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

balances = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in balances:
        balances[user_id] = 0
    await update.message.reply_text(f"আসসালামু আলাইকুম {update.effective_user.first_name}!\nতোমার ব্যালেন্স: {balances[user_id]} টাকা\n\n/balance - ব্যালেন্স দেখো")

async def balance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    bal = balances.get(user_id, 0)
    await update.message.reply_text(f"তোমার ব্যালেন্স: {bal} টাকা")

async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if context.args:
        try:
            amount = int(context.args[0])
            balances[user_id] = balances.get(user_id, 0) + amount
            await update.message.reply_text(f"{amount} টাকা যোগ হইছে! নতুন ব্যালেন্স: {balances[user_id]}")
        except:
            await update.message.reply_text("সঠিক সংখ্যা দাও। যেমন: /add 100")
    else:
        await update.message.reply_text("লিখো: /add 100")

if __name__ == "__main__":
    token = os.environ.get("BOT_TOKEN")
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("balance", balance))
    app.add_handler(CommandHandler("add", add))
    print("Bot চলতেছে...")
    app.run_polling()
