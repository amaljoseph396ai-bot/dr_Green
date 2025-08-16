translations = {
    "en": {
        "welcome": "Hello! How can I help you?",
        "help": "You can ask me about seeds, crops, and farming tips."
    },
    "hi": {
        "welcome": "नमस्ते! मैं आपकी कैसे मदद कर सकता हूँ?",
        "help": "आप मुझसे बीज, फसलों और खेती से जुड़ी जानकारी पूछ सकते हैं।"
    }
}
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

translations = {
    "en": {
        "welcome": "Hello! How can I help you?",
        "help": "You can ask me about seeds, crops, and farming tips."
    },
    "hi": {
        "welcome": "नमस्ते! मैं आपकी कैसे मदद कर सकता हूँ?",
        "help": "आप मुझसे बीज, फसलों और खेती से जुड़ी जानकारी पूछ सकते हैं।"
    }
}

user_lang = {}  # store each user's language

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = user_lang.get(update.effective_chat.id, "en")
    await update.message.reply_text(translations[lang]["welcome"])

async def set_language(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["English", "हिन्दी"]]
    await update.message.reply_text("Choose your language / अपनी भाषा चुनें:", 
                                    reply_markup=ReplyKeyboardMarkup(keyboard, one_time_keyboard=True))

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    chat_id = update.effective_chat.id
    if text == "हिन्दी":
        user_lang[chat_id] = "hi"
        await update.message.reply_text("भाषा हिन्दी पर सेट कर दी गई है ✅")
    elif text == "English":
        user_lang[chat_id] = "en"
        await update.message.reply_text("Language set to English ✅")
    else:
        lang = user_lang.get(chat_id, "en")
        await update.message.reply_text(translations[lang]["help"])

app = Application.builder().token("YOUR_BOT_TOKEN").build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("language", set_language))
app.add_handler(CommandHandler("help", start))
app.add_handler(CommandHandler("echo", handle_message))

app.run_polling()
