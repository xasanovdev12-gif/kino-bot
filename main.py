import logging
import os

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

TOKEN = os.getenv("BOT_TOKEN")
MOVIES = {
    "1": {
        "title": "Qirol sher",
        "year": "2019",
        "rating": "8.5",
        "plot": "Arslonlar qirolligi haqida multfilm",
    },
    "181": {
        "title": "Chaqmoq Makvin",
        "year": "2006",
        "rating": "7.8",
        "plot": "Poygachi mashinalar sarguzashtlari",
    },
}

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message:
        await update.message.reply_text(
            "👋 Kino kodini yuboring (masalan: 1 yoki 181)."
        )


async def get_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    code = update.message.text.strip()
    movie = MOVIES.get(code)
    if movie is None:
        await update.message.reply_text("❌ Bunday kodli kino topilmadi.")
        return

    info = (
        f"🎬 {movie['title']} ({movie['year']})\n"
        f"⭐ {movie['rating']}\n"
        f"📝 {movie['plot']}"
    )
    await update.message.reply_text(info)


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN muhiti o'zgaruvchisi topilmadi!")

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_movie))
    logger.info("Kino bot ishga tushdi")
    app.run_polling()


if __name__ == "__main__":
    main()
