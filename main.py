
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Привет! Добро пожаловать!\n\n"
        "📥 Я Video Downloader Bot.\n"
        "Отправь ссылку на Instagram или TikTok!\n\n"
        "🎬 Скоро здесь появится обработка видео."
    )

async def links(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔗 Ссылку получил!\n"
        "Обработка видео пока настраивается."
    )

app = Application.builder().token(os.environ["BOT_TOKEN"]).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, links))

app.run_polling()
