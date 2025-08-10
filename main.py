from database.Database_crud import crud
from api.site import site_api
from utils.set_bot_commands import set_commands

import handlers.default_handlers
from handlers.custom_handlers import (random_user, random_joke,
                                      joke_history, user_history,
                                      custom_user,)

from telebot.custom_filters import StateFilter

from loader import bot

if __name__ == "__main__":
    bot.add_custom_filter(StateFilter(bot))
    set_commands(bot)
    bot.infinity_polling()