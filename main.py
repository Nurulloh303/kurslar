from telebot import TeleBot
from telebot.types import Message, ReplyKeyboardRemove
from default import make_buttons
from database import Database
from config import ADMIN

TOKEN = "7686864778:AAHrOKPlxZoLch_3Gst2Dk2IMla_i04vGEU"
db = Database()
db.create_table_kurslar()
db.create_table_darslar()
user_dars_temp = {}


bot = TeleBot(TOKEN)
@bot.message_handler(commands=['start'])
def start(message: Message):
    chat_id = message.chat.id
    first_name = message.from_user.first_name
    kurslar = db.get_kurslar()
    if kurslar:
        kurs_nomi_list = []
        for k in kurslar:
            kurs_nomi = k[1]
            kurs_nomi_list.append(kurs_nomi)
        bot.send_message(chat_id,  f"Salom {first_name}! Darslarni tanlang:", reply_markup=make_buttons(kurs_nomi_list, admin_id=chat_id))
    else:
        bot.send_message(chat_id, "Hozircha hech qanday kurs mavjud emas!")


@bot.message_handler(func=lambda message: message.text == "⚙️ Admin buyruqlari")
def admin(message: Message):
    chat_id = message.chat.id
    from_user_id = message.from_user.id
    if chat_id in ADMIN:
        bot.send_message(chat_id, "Admin buyruqlari:\n➕ /add_kurs — Kurs qo‘shish\n➕ /add_dars — Dars qo‘shish")
    else:
        bot.send_message(chat_id, "⛔️ Siz admin emassiz!")

@bot.message_handler(commands=['add_kurs'])
def add_kurs(message: Message):
    chat_id = message.chat.id
    msg = bot.send_message(chat_id, "✍️ Yangi kurs nomini kiriting:")
    bot.register_next_step_handler(msg, save_kurs)

def save_kurs(message: Message):
    chat_id = message.chat.id
    kurs_nomi = message.text.strip()

    if kurs_nomi == "":
        return bot.send_message(chat_id, "🛑 Kurs nomi bosh bolmasligi kerak")
    elif db.get_kurs_id_by_name(kurs_nomi):
        return bot.send_message(chat_id, "🛑 Bu kurs nomi mavjud")

    db.insert_kurslar_nomi(kurs_nomi)
    bot.send_message(message.chat.id, f"✅ '{kurs_nomi}' kursi muvaffaqiyatli qo‘shildi!")


@bot.message_handler(commands=['add_dars'])
def add_dars(message: Message):
    chat_id = message.chat.id
    if chat_id  not in  ADMIN:
        return bot.send_message(chat_id, "⛔️ Siz admin emassiz")
    kurslar = db.get_kurslar()
    if not kurslar:
        return bot.send_message(message.chat.id, "🛑 Hali hech qanday kurs mavjud emas.")
    kurs_nomi_list = []
    for k in kurslar:
        kurs_nomi = k[1]
        kurs_nomi_list.append(kurs_nomi)
    msg = bot.send_message(chat_id, "📚 Qaysi kursga dars qoshmoqhisiz", reply_markup=make_buttons(kurs_nomi_list))
    bot.register_next_step_handler(msg, add_dars_nomi)

def add_dars_nomi(message: Message):
    chat_id = message.chat.id
    kurs_nomi =message.text.strip()
    kurs_id = db.get_kurs_id_by_name(kurs_nomi)
    user_dars_temp[chat_id] = {"kurs_id": kurs_id[0]}
    msg = bot.send_message(chat_id, "✍️ Dars nomini yozing")
    bot.register_next_step_handler(msg, add_dars_matni)

def add_dars_matni(message: Message):
    chat_id = message.chat.id
    dars_nomi = message.text.strip()
    user_dars_temp[chat_id]["dars_nomi"] = dars_nomi
    msg = bot.send_message(message.chat.id, "📄 Dars matnini kiriting:")
    bot.register_next_step_handler(msg, save_dars)

def save_dars(message: Message):
    chat_id = message.chat.id
    matn = message.text.strip()
    data = user_dars_temp.pop(chat_id, None)


    if data is None:
        return bot.send_message(chat_id, "🛑 Xatolik yuz berdi! Avval dars qo‘shish jarayonini boshlang.")

    kurs_id = data['kurs_id']
    dars_nomi = data['dars_nomi']
    db.insert_darslar(kurs_id, dars_nomi, matn)
    bot.send_message(chat_id, f"✅ Dars '{dars_nomi}' muvaffaqiyatli qo‘shildi!", reply_markup=ReplyKeyboardRemove())


@bot.message_handler(func=lambda message: True)
def kurs_yoki_dars(message: Message):
    kurs = db.get_kurs_id_by_name(message.text.strip())
    if kurs:
        darslar = db.get_darslar_by_kurslar(kurs[0])
        if darslar:
            dars_nomi_list = [d[1] for d in darslar]
            msg = bot.send_message(message.chat.id, "📚 Darsni tanlang:",
                                   reply_markup=make_buttons(dars_nomi_list, row_width=1))
            bot.register_next_step_handler(msg, darsni_korsat)
        else:
            bot.send_message(message.chat.id, "❌ Bu kursda hech qanday dars mavjud emas.")
    else:
        dars = db.get_dars_by_nomi(message.text.strip())
        if dars:
            bot.send_message(message.chat.id, f"📄 {message.text.strip()} dars matni:\n\n{dars[0]}")


def darsni_korsat(message: Message):
    dars_nomi = message.text.strip()
    dars = db.get_dars_by_nomi(dars_nomi)

    if dars:
        bot.send_message(
            message.chat.id,
            f"📄 *{dars_nomi}* dars matni:\n\n{dars[0]}",
            parse_mode="Markdown"
        )
    else:
        bot.send_message(message.chat.id, "❌ Bunday dars topilmadi.")


if __name__ == '__main__':
    print("Bot ishladi...")
    bot.infinity_polling()