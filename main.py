import logging
import os

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.error import TelegramError
from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

TOKEN = os.getenv("BOT_TOKEN")
CHANNELS = [
    {"id": "-1003440082304", "link": "https://t.me/+zdEKo4sH1qY2Nzcy"},
]
INSTAGRAM_LINK = os.getenv("INSTAGRAM_LINK", "https://www.instagram.com/")
MOVIES = {
    "1": {
        "title": "Qirol sher",
        "year": "2019",
        "rating": "8.5",
        "plot": "Arslonlar qirolligi haqida multfilm",
        "video": "https://t.me/kunfu_pand/297",
    },
    "181": {
        "title": "Chaqmoq Makvin",
        "year": "2006",
        "rating": "7.8",
        "plot": "Poygachi mashinalar sarguzashtlari",
        "video": "https://t.me/chaqmoq_makvin4/5",
    },
}
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def is_subscribed_all(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if user is None:
        return False
    for channel in CHANNELS:
        try:
            member = await context.bot.get_chat_member(channel["id"], user.id)
            if member.status in ("left", "kicked"):
                return False
            if member.status == "restricted" and not getattr(member, "is_member", False):
                return False
        except TelegramError:
            logger.exception("Kanal a'zoligini tekshirish amalga oshmadi")
            return False
    return True


def subscribe_keyboard():
    buttons = [
        [InlineKeyboardButton(f"🔗 {i}-kanalga obuna", url=channel["link"])]
        for i, channel in enumerate(CHANNELS, start=1)
    ]
    buttons.append([InlineKeyboardButton("📸 Instagram sahifamiz", url=INSTAGRAM_LINK)])
    buttons.append([InlineKeyboardButton("✅ Tekshirish", callback_data="check_sub")])
    return InlineKeyboardMarkup(buttons)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return
    if not await is_subscribed_all(update, context):
        await update.message.reply_text(
            "🛑 Botdan foydalanish uchun kanalga obuna bo'ling!",
            reply_markup=subscribe_keyboard(),
        )
        return
    await update.message.reply_text("👋 Kino kodini yuboring (masalan: 1 yoki 181).")


async def check_sub_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    if query is None:
        return
    if await is_subscribed_all(update, context):
        if query.message:
            await query.message.edit_text("✅ Rahmat! Endi kino kodini yuboring:")
        await query.answer()
    else:
        await query.answer("❌ Hali obuna bo'lmadingiz!", show_alert=True)


async def get_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return
    if not await is_subscribed_all(update, context):
        await update.message.reply_text(
            "🚫 Avval obuna bo'ling!", reply_markup=subscribe_keyboard()
        )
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
    try:
        await update.message.reply_video(video=movie["video"], supports_streaming=True)
    except TelegramError:
        logger.exception("Kino videosini yuborib bo'lmadi")
        await update.message.reply_text("Videoni yuborishda xatolik. Havolani tekshiring.")


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN muhiti o'zgaruvchisi topilmadi!")
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(check_sub_callback, pattern="^check_sub$"))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_movie))
    logger.info("Kino bot ishga tushdi")
    app.run_polling()


if __name__ == "__main__":
    main()
