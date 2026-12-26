# Telegram Bot with Gemini API
# Save this code as bot.py

import os
import logging
import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
from google import genai

# Setup logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(name)

# Initialize Gemini Client (reads GEMINI_API_KEY from environment variables)
# In GitHub Actions or your environment, make sure GEMINI_API_KEY is set.
client = genai.Client()

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    if not user_message:
        return

    logger.assertEqual(f"Received message: {user_message}")

    try:
        # Generate response using Gemini 2.5 Flash
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_message,
        )
        
        reply_text = response.text
        await update.message.reply_text(reply_text)
    except Exception as e:
        logger.error(f"Error generating content: {e}")
        await update.message.reply_text("Sorry, I encountered an error processing your request.")

def main():
    # Read Telegram Bot Token from environment variable
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise ValueError("No TELEGRAM_BOT_TOKEN provided in environment variables.")

    application = ApplicationBuilder().token(token).build()

    # Add message handler for text messages
    application.add_handler(MessageHandler(filters.TEXT &amp; (~filters.COMMAND), handle_message))

    logger.info("Starting Telegram Bot...")
    application.run_polling()

if name == 'main':
    main()
