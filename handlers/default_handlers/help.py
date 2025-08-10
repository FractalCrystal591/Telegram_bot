from telebot.types import Message

from config_data.config import DEFAULT_COMMANDS, CUSTOM_COMMANDS
from loader import bot

@bot.message_handler(commands=["help"])
def bot_help(message: Message):
    text = [f"/{command} - {desk}" for command, desk in DEFAULT_COMMANDS]
    c_text = [f"/{command} - {desk}" for command, desk in CUSTOM_COMMANDS]

    text.extend(c_text)

    bot.reply_to(message, "\n".join(text))