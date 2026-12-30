import os

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

BOT_TOKEN = os.getenv("BOT_TOKEN")

movies = {
    "45": {
        "title": "qasoskorlar",
        "year": "2026",
        "rating": "8.5",
        "plot": "qasoskorlar 5",
    },
    "181": {
        "title": "Chaqmoq Makvin",
        "year": "2006",
        "rating": "7.8",
        "plot": "Poygachi mashinalar sarguzashtlari",
    },
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Xush kelibsiz! Kino kodini yuboring (Masalan: 45 yoki 181)"
    )


async def get_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    code = update.message.text.strip().upper()
    if code in movies:
        movie = movies[code]
        info = (
            f"🎬 {movie['title']} ({movie['year']})\n"
            f"⭐ {movie['rating']}\n"
            f"📝 {movie['plot']}"
        )
        await update.message.reply_text(info)
    else:
        await update.message.reply_text("❌ Bunday kodli kino topilmadi.")


def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN muhit o'zgaruvchisi sozlanmagan.")

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_movie))
    print("🤖 Bot ishga tushdi...")
    app.run_polling()


if __name__ == "__main__":
    main()
