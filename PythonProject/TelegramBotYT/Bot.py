import telebot

bot = telebot.TeleBot("7805577831:AAEgieFeB0fVRqcZLPUVev1UOEU8YLV-E_Y", parse_mode=None)

@bot.message_handler(commands=['start'])
def send_welcome(message):
	bot.reply_to(message, "Салам")

@bot.message_handler(func=lambda m: True)
def echo_all(message):
	bot.reply_to(message, message.text)

@bot.message_handler(content_types= ["photo","sticker"])
def hundel_message(message):
    bot.reply_to(message, "Шляпа")

bot.infinity_polling()