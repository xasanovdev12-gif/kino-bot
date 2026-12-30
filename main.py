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

VIDEOS = {
    "45": "https://t.me/drededf/3",
    "181": "https://t.me/chaqmoq_makvin4/5",
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Kino kodini yuboring.")


async def send_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    code = update.message.text.strip()
    video_url = VIDEOS.get(code)

    if video_url:
        await update.message.reply_video(
            video=video_url,
            supports_streaming=True,
        )
    else:
        await update.message.reply_text("Bunday kodli video topilmadi.")


def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN muhit o'zgaruvchisi sozlanmagan.")

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, send_video))
    print("Bot ishga tushdi...")
    app.run_polling()


if __name__ == "__main__":
    main()
