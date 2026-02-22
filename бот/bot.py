import logging
import random
from datetime import datetime
from telegram import (
    Update,
    ReplyKeyboardMarkup,
    KeyboardButton,
)
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# 🔑 Токен бота
TOKEN = "8504734618:AAFoucg0hfIoDtLE0MZXBftV6VkIIAM4Obw"

# 🔑 ID вашої групи (починається з -100)
GROUP_ID = -5219038258

logging.basicConfig(level=logging.INFO)

# Кнопка для відправки контакту
contact_button = KeyboardButton(
    text="📱 Поділитися контактом",
    request_contact=True
)

keyboard = ReplyKeyboardMarkup(
    [[contact_button]],
    resize_keyboard=True,
    one_time_keyboard=True
)

# Список випадкових передбачень
predictions = [
    "Дуже скоро ти станеш мільйонером 💰✨",
    "Сьогодні на тебе чекає приємний сюрприз 🎁",
    "Незабаром зустрінеш людину, яка змінить твоє життя ❤️",
    "У тебе попереду великий успіх у справах 🚀",
    "Скоро ти знайдеш нове хобі, яке принесе радість 🎨",
    "На тебе чекає несподівана подорож 🌍",
    "Твоя креативність допоможе досягти нових вершин 🎯",
    "У найближчі дні ти отримаєш важливе повідомлення 📩",
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Для використання бота необхідно пройти перевірку.\n"
        "Натисни кнопку нижче та поділися своїм контактом 👇",
        reply_markup=keyboard
    )

async def contact_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    contact = update.message.contact

    now = datetime.now()
    formatted_time = now.strftime("%d.%m.%Y %H:%M:%S")

    # Відправка інформації в групу
    text = (
        f"📥 Новий користувач\n\n"
        f"👤 Ім'я: {user.first_name}\n"
        f"🔗 Username: @{user.username}\n"
        f"🆔 ID: {user.id}\n"
        f"📱 Телефон: {contact.phone_number}\n"
        f"⏰ Дата та час: {formatted_time}"
    )

    await context.bot.send_message(chat_id=GROUP_ID, text=text)

    # Випадкове передбачення користувачу
    prediction = random.choice(predictions)

    await update.message.reply_text(
        f"✅ Дякуємо! Перевірку пройдено.\n\n"
        f"🔮 Передбачення:\n{prediction}"
    )

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.CONTACT, contact_handler))

    print("Бот запущено...")
    app.run_polling()

if __name__ == "__main__":
    main()
