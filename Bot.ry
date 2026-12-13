
import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("Не найден BOT_TOKEN в GitHub Secrets")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "Привет! 👋 Добро пожаловать в NeiroPraktikal!\n\n"
        "Здесь будут полезные практические материалы "
        "и инструменты на основе искусственного интеллекта."
    )

@bot.message_handler(func=lambda message: True)
def reply(message):
    bot.reply_to(
        message,
        "Спасибо за сообщение! 🤖 NeiroPraktikal скоро предложит тебе полезные возможности."
    )

print("NeiroPraktikal запущен!")
bot.infinity_polling()
