from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from typing import Optional
from config import ADMIN


def make_buttons(names: list, row_width: int = 2, back=True, admin_id: Optional[int] = None):
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=row_width)

    buttons = []
    for name in names:
        btn = KeyboardButton(name)
        buttons.append(btn)

    markup.add(*buttons)

    if admin_id in ADMIN:
        markup.add(KeyboardButton("⚙️ Admin buyruqlari"))

    return markup





