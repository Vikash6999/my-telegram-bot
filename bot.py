import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Logging setup
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Replace with your actual Telegram Bot Token
BOT_TOKEN = "8796307768:AAGD9vNEbhjCmnw8p9ghDh2NSA_UtuT0L44"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("नमस्ते! मैं आपका टेलीग्राम बोट हूँ। बताइए मैं आपकी क्या मदद कर सकता हूँ?")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Replies back with the same message
    await update.message.reply_text(update.message.text)

if __name__ == '__main__':
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    
    print("Bot is running...")
    app.run_polling()
