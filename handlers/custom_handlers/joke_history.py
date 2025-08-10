from telegram_bot_calendar import DetailedTelegramCalendar
from telebot.types import Message, CallbackQuery
from telebot.handler_backends import State, StatesGroup
from loader import bot
from database.common.models import Joke
from peewee import fn

class JokeByDate(StatesGroup):
    joke_by_date = State()


@bot.message_handler(commands=["jokes_by_date"])
def choose_date_of_jokes(message: Message):
    bot.set_state(message.from_user.id, JokeByDate.joke_by_date, message.chat.id)
    calendar, step = DetailedTelegramCalendar().build()
    bot.send_message(message.chat.id, f"Выберите дату ({step}):", reply_markup=calendar)


@bot.callback_query_handler(state=JokeByDate.joke_by_date)
def handle_calendar_of_jokes(call: CallbackQuery):
    calendar_obj = DetailedTelegramCalendar()
    result, key, step = calendar_obj.process(call.data)

    if not result and key:
        bot.edit_message_text(
            f"Выберите дату ({step}):",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=key
        )
        return

    if result:
        selected_date = result
        bot.edit_message_text(
            f"Вы выбрали: {selected_date}",
            call.message.chat.id,
            call.message.message_id
        )

        jokes = list(Joke.select().where(fn.DATE(Joke.date_time) == selected_date))

        if not jokes:
            bot.send_message(call.message.chat.id, "Шутки не найдены.")
        else:
            for joke in jokes:
                text = f"{joke.setup}\n\n{joke.punchline}"
                bot.send_message(call.message.chat.id, text)

        bot.delete_state(call.from_user.id, call.message.chat.id)

