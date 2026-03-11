import telebot
import openai

# Telegram bot token
TELEGRAM_TOKEN = ""
bot = telebot.TeleBot(TELEGRAM_TOKEN)

# OpenAI API key
OPENAI_API_KEY = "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"
openai.api_key = OPENAI_API_KEY

# Handle messages
@bot.message_handler(func=lambda message: True)
def chat(message):
    user_msg = message.text
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role":"user","content":user_msg}],
        temperature=0.7
    )
    reply = response['choices'][0]['message']['content']
    bot.reply_to(message, reply)

print("AI Chat Bot chal raha hai 🚀")
bot.infinity_polling()