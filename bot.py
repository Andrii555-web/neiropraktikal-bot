
import os
import json
import urllib.request
import urllib.error
import urllib.parse
import telebot

BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not BOT_TOKEN or not GEMINI_API_KEY:
    raise RuntimeError("Не найдены BOT_TOKEN или GEMINI_API_KEY в Secrets")

bot = telebot.TeleBot(BOT_TOKEN)

def ask_gemini(prompt):
    model = "gemini-2.5-flash"
    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{model}:generateContent?"
        + urllib.parse.urlencode({"key": GEMINI_API_KEY})
    )

    data = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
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
            return "Не удалось получить ответ. Попробуй задать вопрос иначе."

        parts = candidates[0].get("content", {}).get("parts", [])
        answer = "\n".join(
            part.get("text", "") for part in parts if part.get("text")
        )

        return answer or "Не удалось сформировать ответ."

    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        print("Ошибка Gemini:", error.code, details)
        return "Сервис ИИ временно недоступен. Попробуй немного позже."

    except Exception as error:
        print("Ошибка:", error)
        return "Произошла ошибка. Попробуй отправить сообщение ещё раз."


@bot.message_handler(commands=["start", "help"])
def start(message):
    bot.reply_to(
        message,
        "Привет! Я NeiroPraktikal 🤖\n\n"
        "Я помогу с вопросами, идеями, текстами и полезными задачами.\n"
        "Просто напиши мне сообщение."
    )


@bot.message_handler(content_types=["text"])
def handle_message(message):
    bot.send_chat_action(message.chat.id, "typing")
    answer = ask_gemini(message.text)

    for i in range(0, len(answer), 4000):
        bot.send_message(message.chat.id, answer[i:i + 4000])


if __name__ == "__main__":
    print("NeiroPraktikal Bot запущен")
    bot.infinity_polling(
        timeout=30,
        long_polling_timeout=30,
        skip_pending=True
    )
