
from loader import bot
from api.site import site_api, url
from telebot.handler_backends import State, StatesGroup
from telebot.types import Message, CallbackQuery
from keyboards.inline import get_pagination_markup

storage = {}

class CustomUser(StatesGroup):
    results = State()
    gender = State()
    nat = State()


@bot.message_handler(commands=["custom_user"])
def custom_user(message: Message):
    chat_id = message.chat.id
    storage[chat_id] = {}
    bot.set_state(message.from_user.id, CustomUser.results, chat_id)
    bot.send_message(chat_id, "Введите кол-во пользователей:")


@bot.message_handler(state=CustomUser.results)
def count_of_users(message: Message):
    chat_id = message.chat.id
    try:
        storage[chat_id]["results"] = int(message.text)
        bot.set_state(message.from_user.id, CustomUser.gender, chat_id)
        bot.send_message(chat_id, "Введите пол (M / F):")
    except ValueError:
        bot.send_message(chat_id, "Пожалуйста, введите число.")


@bot.message_handler(state=CustomUser.gender)
def gender(message: Message):
    chat_id = message.chat.id
    gender = message.text.strip().lower()

    if gender == "m":
        storage[chat_id]["gender"] = "male"
    elif gender == "f":
        storage[chat_id]["gender"] = "female"
    else:
        bot.send_message(chat_id, "Пожалуйста, введите корректный запрос.")
        return

    bot.set_state(message.from_user.id, CustomUser.nat, chat_id)
    bot.send_message(chat_id, "Введите национальность (us, gb, fr, de, ru)")

@bot.message_handler(state=CustomUser.nat)
def nationality(message: Message):
    chat_id = message.chat.id
    nat = message.text.strip().lower()

    if nat not in ["us", "gb", "fr", "de", "ru"]:
        bot.send_message(chat_id, "Введите допустимую национальность.")
        return

    state = storage.get(chat_id)
    state["nat"] = nat

    data = site_api.get_custom_user(
        url=url,
        results=state["results"],
        gender=state["gender"],
        nat=nat,
    )

    if not data:
        bot.send_message(chat_id, "Пользователи не найдены.")
        return

    state["objects"] = data
    state["current_page"] = 1

    text = data[0]
    markup = get_pagination_markup(1, len(data))
    sent = bot.send_message(chat_id, text, reply_markup=markup, parse_mode="HTML")
    state["message_id"] = sent.message_id


def show_user_page(chat_id, page, message_id):
    state = storage.get(chat_id)
    if not state:
        return

    users = state["objects"]
    total_pages = len(users)

    if page < 1 or page > total_pages:
        return

    state["current_page"] = page
    markup = get_pagination_markup(page, total_pages)

    try:
        bot.edit_message_text(
            text=users[page - 1],
            chat_id=chat_id,
            message_id=message_id,
            reply_markup=markup,
            parse_mode="HTML",
        )
    except Exception:
        sent = bot.send_message(chat_id, users[page - 1], reply_markup=markup, parse_mode="HTML")
        state["message_id"] = sent.message_id


    # if page == total_pages:
    #     storage.pop(chat_id, None)
    #     try:
    #         bot.delete_state(chat_id, chat_id)
    #     except Exception:
    #         pass



@bot.callback_query_handler(state=CustomUser.nat, func=lambda call: call.data in ["page_prev", "page_next"])
def paginate_results(call: CallbackQuery):
    chat_id = call.message.chat.id
    state = storage.get(chat_id)

    if not state:
        return

    current_page = state.get("current_page", 1)
    total_pages = len(state["objects"])

    if call.data == "page_next":
        if current_page < total_pages:
            current_page += 1
    elif call.data == "page_prev":
        if current_page > 1:
            current_page -= 1

    show_user_page(chat_id, current_page, state["message_id"])


@bot.callback_query_handler(state=CustomUser.nat, func=lambda call: call.data == "cancel")
def cancel(call: CallbackQuery):
    chat_id = call.message.chat.id

    try:
        bot.delete_message(chat_id, call.message.message_id)
    except Exception:
        pass

    storage.pop(chat_id, None)

    try:
        bot.delete_state(call.from_user.id, chat_id)
    except Exception:
        pass

    bot.send_message(chat_id, "Действие команды отменено.")