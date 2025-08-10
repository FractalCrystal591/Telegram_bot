from loader import bot
from api.site import site_api, url

from telebot.types import Message


@bot.message_handler(commands=["random_user"])
def random_user(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Получение пользователя...")
    response = site_api.get_random_user()
    data = response(url=url)

    bot.send_message(message.from_user.id, "".join(data))
