import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

# sudo nano /etc/systemd/system/tg_bot.service

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    """Handles /start command"""
    await update.message.reply_text(
        f"Undermaintenance",
    )

# 1. Replace with your actual Bot Token
TOKEN = "8575488735:AAGL58u-3spwhq6c96dv1v4uLUk4d3ZZxXA"
# 2. Path to your maintenance image
IMAGE_PATH = 'maintenance.jpg' 

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def maintenance_response(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Responds to any message with an image and a specific caption."""
    print("maintenance_response")
    try:
        with open(IMAGE_PATH, 'rb') as photo:
            await update.message.reply_photo(
                photo=photo,
                caption="⚠️ **Under Maintenance** \n\nWe are currently updating our systems. Please check back later!"
            )
    except FileNotFoundError:
        # Fallback if the image file is missing
        await update.message.reply_text("Under Maintenance (Image not found).")

if __name__ == '__main__':
    # Build the application
    application = ApplicationBuilder().token(TOKEN).build()
    
    # Handle all messages (text, photo, stickers, etc.)
    maintenance_handler = MessageHandler(filters.ALL, maintenance_response)
    application.add_handler(maintenance_handler)
    
    print("Bot is running... Press Ctrl+C to stop.")
    application.run_polling()