
import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = InlineKeyboardMarkup(row_width=2)

    keyboard.add(
        InlineKeyboardButton(
            "▶️ YouTube",
            url="https://tusharbairagi.online/dev/youtube?coupon=pgwfnF19&id=6925240757"
        ),
        InlineKeyboardButton(
            "📸 Instagram Followers",
            url="https://tusharbairagi.online/dev/Instagram-follower?coupon=pgwfnF19&id=6925240757"
        ),
        InlineKeyboardButton(
            "📱 Free Recharge",
            url="https://tusharbairagi.online/dev/free-recharge?coupon=pgwfnF19&id=6925240757"
        ),
        InlineKeyboardButton(
            "🎮 Free Fire",
            url="https://tusharbairagi.online/dev/free-fire?coupon=pgwfnF19&id=6925240757"
        )
    )

    bot.send_message(
        message.chat.id,
        "👋 স্বাগতম!\n\nনিচের মেনু থেকে আপনার পছন্দের সার্ভিস নির্বাচন করুন।",
        reply_markup=keyboard
    )

bot.infinity_polling()
