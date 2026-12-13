
import os
import json
import urllib.request
import urllib.error
import urllib.parse
import telebot

BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

MODEL = "gemini-3.5-flash-lite"

if not BOT_TOKEN:
    raise RuntimeError("Не найден BOT_TOKEN")

if not GEMINI_API_KEY:
    raise RuntimeError("Не найден GEMINI_API_KEY")

bot = telebot.TeleBot(BOT_TOKEN)


def ask_gemini(prompt):
    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{MODEL}:generateContent?"
        + urllib.parse.urlencode({"key": GEMINI_API_KEY})
    )

    data = {
        "contents": [{
            "parts": [{"text": prompt}]
        }]
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        candidates = result.get("candidates", [])

        if not candidates:
            return "Gemini не сформировал ответ. Попробуй ещё раз."

        parts = candidates[0].get("content", {}).get("parts", [])

        answer = "\n".join(
            part.get("text", "")
            for part in parts
            if part.get("text")
        )

        return answer or "Получен пустой ответ от Gemini."

    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        print("GEMINI HTTP ERROR:", error.code, details)
        return f"Ошибка Gemini API: {error.code}. Проверь ключ и доступ к модели."

    except Exception as error:
        print("GEMINI ERROR:", repr(error))
        return "Не удалось связаться с Gemini. Попробуй позже."


@bot.message_handler(commands=["start", "help"])
def start(message):
    bot.reply_to(
        message,
        "Привет! Я NeiroPraktikal 🤖\n\n"
        "Я работаю на искусственном интеллекте Gemini.\n"
        "Задай мне любой вопрос!"
    )


@bot.message_handler(content_types=["text"])
def handle_message(message):
    try:
        bot.send_chat_action(message.chat.id, "typing")
        answer = ask_gemini(message.text)

        for i in range(0, len(answer), 4000):
            bot.send_message(message.chat.id, answer[i:i + 4000])

    except Exception as error:
        print("TELEGRAM ERROR:", repr(error))
        bot.reply_to(message, "Произошла ошибка. Попробуй ещё раз.")


if __name__ == "__main__":
    print("NeiroPraktikal запущен. Модель:", MODEL)

    bot.infinity_polling(
        timeout=30,
        long_polling_timeout=30,
        skip_pending=True
    )
