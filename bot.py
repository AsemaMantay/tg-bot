from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "ВАШ_ТОКЕН"

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if "сколько стоит" in text or "цена" in text:
        await update.message.reply_text(
            "Стоимость курса зависит от формата и длительности. Могу записать вас на бесплатный пробный урок, чтобы подобрать оптимальный курс."
        )
    elif "когда проходят" in text or "расписание" in text:
        await update.message.reply_text(
            "У нас есть утренние, дневные и вечерние группы. Я могу отправить точное расписание."
        )
    elif "корпоративные" in text:
        await update.message.reply_text(
            "Я передам ваш вопрос менеджеру."
        )
    else:
        await update.message.reply_text(
            "Я могу ответить на вопросы о стоимости, расписании, формате занятий и пробном уроке. Если вопрос нестандартный, я передам его менеджеру."
        )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я виртуальный помощник школы английского языка. Задайте мне вопрос про курсы, расписание или пробный урок."
    )

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()
