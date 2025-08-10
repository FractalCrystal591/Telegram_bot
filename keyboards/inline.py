from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_pagination_markup(page: int, total: int):
    markup = InlineKeyboardMarkup()
    buttons = []

    if page > 1:
        buttons.append(InlineKeyboardButton("⬅️ Назад", callback_data="page_prev"))
    if page < total:
        buttons.append(InlineKeyboardButton("Вперёд ➡️", callback_data="page_next"))

    cancel_button = InlineKeyboardButton("❌ Отмена", callback_data="cancel")

    markup.row(*buttons)
    markup.row(cancel_button)
    return markup