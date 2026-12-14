import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("🛒 خرید یوسی", callback_data="buy"),
        InlineKeyboardButton("💰 قیمت‌ها", callback_data="prices"),
        InlineKeyboardButton("📦 سفارش‌های من", callback_data="orders"),
        InlineKeyboardButton("💳 شارژ حساب", callback_data="balance"),
        InlineKeyboardButton("👨‍💻 پشتیبانی", callback_data="support"),
        InlineKeyboardButton("🌐 English", callback_data="english")
    )
    bot.send_message(
        message.chat.id,
        "🌟 به تخار استور خوش آمدید!\n\n"
        "فروش سریع و مطمئن یوسی پابجی موبایل",
        reply_markup=keyboard
    )

@bot.callback_query_handler(func=lambda call: True)
def buttons(call):
    messages = {
        "buy": "🛒 برای خرید یوسی، لطفاً با پشتیبانی تماس بگیرید.",
        "prices": "💰 قیمت‌ها به‌زودی اضافه می‌شوند.",
        "orders": "📦 هنوز سفارشی ثبت نشده است.",
        "balance": "💳 برای شارژ حساب با پشتیبانی تماس بگیرید.",
        "support": "👨‍💻 پشتیبانی تخار استور: @Takhar_storeBot",
        "english": "Welcome to Takhar Store! 🇬🇧"
    }
    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, messages.get(call.data, "Please try again."))

bot.infinity_polling()
