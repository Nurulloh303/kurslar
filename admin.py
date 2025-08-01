from config import ADMIN
from main import bot
from telebot.types import Message, ReplyKeyboardRemove
from default import make_buttons

admin_button_name = [
    "➕Python kusiga malumot qoshish",
    "➕C++ kursiga malumot qoshish",
    "➕C kursiga malumot qoshish",
    "➕Java kursiga malumot qoshish",
    "➕Go kursiga malumot qoshish",
    "➕ Rust kursiga malumot qoshish",
]

KURSLAR = {}

@bot.message_handler(func=lambda message: message.text == "Admin buyruqlari")
def reaction_to_admin(message: Message):
    chat_id = message.chat.id
    from_user_id = message.from_user.id
    if from_user_id in ADMIN:
        bot.send_message(chat_id, "Admin buyruqlari", reply_markup=make_buttons(admin_button_name))


# @bot.message_handler(func=lambda message: message.text == "➕Python kusiga malumot qoshish")
# def reaction_to_python(message: Message):
#     chat_id = message.chat.id
#     from_user_id = message.from_user.id
#     if from_user_id in ADMIN:
#         msg = bot.send_message(chat_id, "Malumotni kiriting: ", reply_markup=ReplyKeyboardRemove())
#         bot.register_next_step_message(msg)