import telebot
from config import BOT_TOKEN, OWNER_ID, SUPPORT_BOT, DRAW_CHANNEL

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "البوت اشتغل تمام يا معلم ✨")

if __name__ == "__main__":
    bot.infinity_polling()
