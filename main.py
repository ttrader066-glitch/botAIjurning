import logging
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from utils import process_audio, daily_summary, ask_reflective_questions
from apscheduler.schedulers.asyncio import AsyncIOScheduler

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

journal_dir = "journal_entries"
os.makedirs(journal_dir, exist_ok=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Cześć! Nagraj swoją wiadomość głosową, a ja ją zapiszę i zadam Ci pytania pogłębiające.")

async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    file = await context.bot.get_file(update.message.voice.file_id)
    file_path = f"{journal_dir}/{update.message.from_user.id}_{update.message.message_id}.ogg"
    await file.download_to_drive(file_path)

    response = process_audio(file_path)
    await update.message.reply_text(response)

async def summary(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = daily_summary(update.message.from_user.id)
    await update.message.reply_text(text)

def remind_journal(application):
    async def reminder():
        for chat_id in application.chat_data:
            try:
                await application.bot.send_message(chat_id=chat_id, text="Czas na Twój głosowy wpis do dziennika! 📓🎙️")
            except Exception:
                pass
    return reminder

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("summary", summary))
    app.add_handler(MessageHandler(filters.VOICE, handle_voice))

    scheduler = AsyncIOScheduler()
    for hour in [8, 12, 17, 21]:
        scheduler.add_job(remind_journal(app), "cron", hour=hour)
    scheduler.start()

    app.run_polling()