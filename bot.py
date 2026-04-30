import os, requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from utils.logger import log

TELEGRAM_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
SERVICE_URL    = os.getenv('SERVICE_URL', 'http://localhost:5000')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Hi! Use /publish <topic> to create & upload a video.')

async def publish(update: Update, context: ContextTypes.DEFAULT_TYPE):
    topic = ' '.join(context.args) if context.args else '5 interesting facts about space'
    await update.message.reply_text(f'Publishing: {topic}...')
    try:
        r = requests.get(f"{SERVICE_URL}/publish", params={'topic': topic}, timeout=900)
        if r.status_code == 200:
            await update.message.reply_text('✅ Published successfully!')
        else:
            await update.message.reply_text(f'❌ Publish failed: {r.text}')
    except Exception as e:
        await update.message.reply_text(f'Error: {e}')

if __name__ == '__main__':
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('publish', publish))
    log('Starting Telegram bot...')
    app.run_polling()