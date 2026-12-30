from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

BOT_TOKEN = "YANGI_TOKENNI_SHU_YERGA_QOYING"

movies = {
    "1": {
        "title": "Qirol sher",
        "year": "2019",
        "rating": "8.5",
        "plot": "Arslonlar qirolligi haqida multfilm",
        "video": "https://t.me/kunfu_pand/297"
    },
    "181": {
        "title": "Chaqmoq Makvin",
        "year": "2006",
        "rating": "7.8",
        "plot": "Poygachi mashinalar sarguzashtlari",
        "video": "https://t.me/chaqmoq_makvin4/5"
    }
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Xush kelibsiz! Kino kodini yuboring (Masalan: 1 yoki 181)")

async def get_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    code = update.message.text.strip().upper()
    if code in movies:
        m = movies[code]
        info = f"🎬 {m['title']} ({m['year']})\n⭐ {m['rating']}\n📝 {m['plot']}"
        await update.message.reply_text(info)
        await update.message.reply_video(video=m["video"], supports_streaming=True)
    else:
        await update.message.reply_text("❌ Bunday kodli kino topilmadi.")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_movie))
    print("🤖 Bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()