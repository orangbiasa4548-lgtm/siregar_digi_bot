import os
import telebot

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message,
        "Halo Siregar! 👋\n"
        "Bot Telegram Anda sudah AKTIF.\n\n"
        "Akun Digiflazz Anda belum diverifikasi,\n"
        "jadi fitur pembelian belum aktif.\n\n"
        "Perintah yang tersedia:\n"
        "/start - Mulai\n"
        "/help - Bantuan\n"
        "/status - Status bot\n"
        "/info - Info bot"
    )

@bot.message_handler(commands=['help'])
def help(message):
    bot.reply_to(message,
        "Perintah yang bisa digunakan:\n"
        "/start - Mulai bot\n"
        "/help - Bantuan\n"
        "/status - Cek apakah bot hidup\n"
        "/info - Info bot dan Digiflazz"
    )

@bot.message_handler(commands=['status'])
def status(message):
    bot.reply_to(message, "Bot aktif dan siap digunakan 🔥")

@bot.message_handler(commands=['info'])
def info(message):
    bot.reply_to(message,
        "Bot masih menunggu verifikasi Digiflazz.\n"
        "Fitur transaksi akan diaktifkan setelah API Key tersedia."
    )

print("Bot is running...")
bot.infinity_polling()
