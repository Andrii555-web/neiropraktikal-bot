
import os
import json
import urllib.request
import urllib.error
import telebot

TOKEN = os.getenv("BOT_TOKEN")
GEMINI_KEY = os.getenv("GEMINI_API_KEY")

if not TOKEN:
    raise RuntimeError("Не найден BOT_TOKEN")

if not GEMINI_KEY:
    raise RuntimeError("Не найден GEMINI_API_KEY")

bot = telebot.TeleBot(TOKEN)

def ask_gemini(question):
    url = (
        "https://generativelanguage.googleapis.com/"
        "v1beta/models/gemini-2.5-flash:generateContent"
    )

    data = {
        "contents": [{
            "parts": [{"text":
                "Ты помощник проекта NeiroPraktikal. "
                "Отвечай на русском языке, понятно, "
                "дружелюбно и практически. "
                "Помогай пользователям с нейросетями, "
                "инструментами и заработком в интернете. "
                "Не выдумывай факты.\n\n"
                + question
            }]
        }]
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": GEMINI_KEY
        },
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=60) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["candidates"][0]["content"]["parts"][0]["text"]


@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "Привет! 👋 Добро пожаловать в NeiroPraktikal!\n\n"
        "Я твой AI-помощник на базе Google Gemini.\n"
        "Задавай любой вопрос!"
    )


@bot.message_handler(content_types=["text"])
def reply(message):
    try:
        answer = ask_gemini(message.text)

        for i in range(0, len(answer), 4000):
            bot.send_message(message.chat.id, answer[i:i+4000])

    except Exception as error:
        print("Ошибка Gemini:", error)
        bot.reply_to(
            message,
            "Извини, сейчас не удалось получить ответ. "
            "Попробуй немного позже."
        )


print("NeiroPraktikal запущен!")
bot.infinity_polling()
