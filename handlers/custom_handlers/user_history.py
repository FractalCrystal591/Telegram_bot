
from telegram_bot_calendar import DetailedTelegramCalendar, LSTEP
from telebot.types import Message, CallbackQuery, InputMediaPhoto
from telebot.handler_backends import State, StatesGroup

from handlers.custom_handlers.joke_history import JokeByDate
from loader import bot
from database.common.models import User
from keyboards.inline import get_pagination_markup

from peewee import fn

storage_users_by_date = {}

class UserByDate(StatesGroup):
    user_by_date = State()


@bot.message_handler(commands=["users_by_date"])
def choose_date_users(message: Message):
    bot.set_state(message.from_user.id, UserByDate.user_by_date, message.chat.id)
    calendar, step = DetailedTelegramCalendar().build()
    bot.send_message(message.chat.id, f"Выберите дату ({step}):", reply_markup=calendar)


@bot.callback_query_handler(state=UserByDate.user_by_date, func=lambda call: call.data.startswith("cbcal_") )
def handle_calendar_of_users(call: CallbackQuery):
    calendar_obj = DetailedTelegramCalendar()
    result, key, step = calendar_obj.process(call.data)

    if not result and key:
        bot.edit_message_text(f"Выберите дату ({step}):", call.message.chat.id, call.message.message_id, reply_markup=key)

    if result:
        selected_date = result
        bot.edit_message_text(f"Вы выбрали: {selected_date}", call.message.chat.id, call.message.message_id)

        users = list(User.select().where(fn.DATE(User.date_time) == selected_date))

        if not users:
            bot.send_message(call.message.chat.id, "Пользователи не найдены")
            return

        storage_users_by_date[call.message.chat.id] = {
            "users": users,
            "page": 1,
        }

        send_user_page(call.message.chat.id, 1)



def send_user_page(chat_id, page):
    data = storage_users_by_date.get(chat_id)
    if not data:
        return

    users = data["users"]

    if page < 1 or page > len(users):
        return

    user = users[page - 1]
    data["page"] = page

    text = (
        f"Title - {user.title}\n"
        f"First Name - {user.first}\n"
        f"Last Name - {user.last}\n"
        f"Full Name - {user.full_name}\n"
        f"Gender - {user.gender}\n"
        f"Nationality - {user.nationality}\n"

        f"Date of birth {user.age}\n"
        f"Age - {user.date_of_birth}\n\n"

        f"Street: {user.location}\n"
        f"City - {user.city}\n"
        f"State - {user.state}\n"
        f"Country - {user.country}\n"
        f"Postcode - {user.postcode}\n\n"

        f"Email - {user.email}\n"

        f"\nRegistered\n"
        f"Date - {user.registered}\n"

        f"\nPhone - {user.phone}\n"
        f"Cell - {user.cell}\n"

        f"Latitude and longitude: {user.coordinates}\n"

        f"Timezone: {user.timezone}\n"
    )

    markup = get_pagination_markup(page, len(users))

    if "message_id" not in data:
        sent = bot.send_photo(chat_id, photo=user.picture, caption=text, parse_mode="HTML", reply_markup=markup)
        data["message_id"] = sent.message_id
    else:
        bot.edit_message_media(
            media=InputMediaPhoto(media=user.picture, caption=text, parse_mode="HTML"),
            chat_id=chat_id,
            message_id=data["message_id"],
            reply_markup=markup
        )



@bot.callback_query_handler(state=UserByDate.user_by_date, func=lambda call: call.data in ["page_prev", "page_next"])
def paginate_user_by_date(call: CallbackQuery):
    chat_id = call.message.chat.id
    data = storage_users_by_date.get(chat_id)

    if not data:
        return

    current_page = data.get("page", 1)

    if call.data == "page_next":
        current_page += 1
    elif call.data == "page_prev":
        current_page -= 1

    send_user_page(chat_id, current_page)


@bot.callback_query_handler(state=UserByDate.user_by_date, func=lambda call: call.data == "cancel")
def cancel(call: CallbackQuery):
    chat_id = call.message.chat.id

    try:
        bot.delete_message(chat_id, call.message.message_id)
    except Exception:
        pass

    try:
        bot.delete_state(call.from_user.id, chat_id)
    except Exception:
        pass

    bot.send_message(chat_id, "Действие команды отменено.")
