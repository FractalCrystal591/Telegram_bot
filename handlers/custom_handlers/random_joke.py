from loader import bot
from api.site import site_api

from telebot.types import Message


@bot.message_handler(commands=["random_joke"])
def random_user(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Sending joke...")

    get_response = site_api.get_random_joke()
    response = get_response()
    result = (f"{response['setup']}\n"
              f"{response['punchline']}")

    bot.send_message(message.from_user.id, result)