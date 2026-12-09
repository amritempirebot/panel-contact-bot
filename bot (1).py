import os
import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
CONTACT_USERNAME = "FFPANELSELL0"
CONTACT_URL = f"https://t.me/{CONTACT_USERNAME}"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "👋 Welcome!\n\n"
        "🔥 You want to buy a panel?\n\n"
        f"📩 Then contact our Telegram username: @{CONTACT_USERNAME}\n\n"
        "Tap the button below to open the contact."
    )
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton(
            f"📩 Contact @{CONTACT_USERNAME}",
            url=CONTACT_URL
        )]
    ])
    await update.message.reply_text(message, reply_markup=keyboard)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update, context)


def main():
    if not BOT_TOKEN:
        raise RuntimeError(
            "BOT_TOKEN is missing. Set it as an environment variable before running."
        )

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    logger.info("Panel contact bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
