import telebot

TOKEN = "ВСТАВЬ_СЮДА_ТОКЕН_БОТА"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привет! Добро пожаловать в NeiroPraktikal! 🤖\n\n"
        "Здесь тебя ждут полезные материалы и практические советы."
    )

@bot.message_handler(func=lambda message: True)
def answer(message):
    bot.send_message(
        message.chat.id,
        "Спасибо за сообщение! Скоро здесь появятся новые возможности."
    )

bot.infinity_polling()
