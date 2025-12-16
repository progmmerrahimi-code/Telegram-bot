# telegram bot
from teleram.ext import Updater, CommandHandler, MessageHnadler, Filters
import os
token = os.environ.get("BOT_TOKEN")
def start(update, context):
    update.message,reply_text("hello welcome dear!")
def echo(update, context):
    update.message.reply(update.message.text)
updater = Update(Token, use_context = True)
dp = updater.dispatcher
dp.add_handler(CommandHandler("start", start))
dp.add_hanlder(MessagHandler(Filters.text & ~Filters.command, echo))
updater.start_polling()
updater.idle()

    
    
