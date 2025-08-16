import logging
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# --------------------------
# CONFIGURATION
# --------------------------
TELEGRAM_BOT_TOKEN = "8055727292:AAE5x19zAq1rlZ6PnM-yQSyLm33S1CH8ONY"
FLOWISE_API_URL = "http://localhost:3000/api/v1/prediction/0252bf46-a629-4a6b-82fd-9f19029fb9d6"  # replace with your Flowise API endpoint

# --------------------------
# LOGGING (for debugging)
# --------------------------
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# --------------------------
# START COMMAND
# --------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello 👋 I'm your AI assistant powered by Flowise! Ask me anything.")

# --------------------------
# HANDLE MESSAGES
# --------------------------
async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    try:
        # Send user message to Flowise API
        response = requests.post(
        FLOWISE_API_URL,
        json={"question": user_message},   # ✅ must use "question"
        headers={"Content-Type": "application/json"}
   )

        if response.status_code == 200:
            bot_reply = response.json().get("text", "⚠️ No reply from Flowise.")
        else:
            bot_reply = f"⚠️ Error from Flowise API (status {response.status_code})"

    except Exception as e:
        bot_reply = f"⚠️ Error: {e}"

    await update.message.reply_text(bot_reply)

# --------------------------
# MAIN FUNCTION
# --------------------------
def main():
    app = Application.builder().token("8055727292:AAE5x19zAq1rlZ6PnM-yQSyLm33S1CH8ONY").build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

    print("✅ Bot is running... Press Ctrl+C to stop.")
    app.run_polling()

if __name__ == "__main__":
    main()
