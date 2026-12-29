from telegram import (
    Update,                # Telegramdan keladigan barcha ma'lumotlar
    InlineKeyboardButton,  # Xabarlar ostidagi tugmalar
    InlineKeyboardMarkup   # Tugmalarni biriktirish (klaviatura)
)
from telegram.ext import (
    ApplicationBuilder,    # Bot dasturini qurish (sozlash)
    CommandHandler,        # /start buyrug'ini tutish
    MessageHandler,        # Matnli xabarlarni tutish
    CallbackQueryHandler,  # Tugma bosilganda ishlash
    ContextTypes,          # Botning ish jarayoni turi
    filters                # Xabarlarni saralash (matn, rasm va hk)
)

# ================== SOZLAMALAR ==================
BOT_TOKEN = "7292095010:AAFkTHN2P249CNkKTknYcUxbxAJqj9bQ2R4"  # BotFather'dan olingan token
CHANNELS = [
    {"id": "-1003440082304", "link": "https://t.me/+zdEKo4sH1qY2Nzcy"},  # Majburiy kanallar ro'yxati
]
INSTAGRAM_LINK = "https://www.instagram.com/username/"  # Instagram sahifa manzili

# ================== KINO BAZASI ==================
movies = {
    "1": {
        "title": "Qirol sher",                         # Kino nomi
        "year": "2019",                                 # Chiqarilgan yili
        "rating": "8.5",                                # Reytingi
        "plot": "Arslonlar qirolligi haqida multfilm",  # Mazmuni
        "video":"https://t.me/kunfu_pand/297"           # Video havolasi
    },
    "181": {
        "title": "Chaqmoq Makvin",                      # Kino nomi
        "year": "2006",                                 # Chiqarilgan yili
        "rating": "7.8",                                # Reytingi
        "plot": "Poygachi mashinalar sarguzashtlari",   # Mazmuni
        "video": "https://t.me/chaqmoq_makvin4/5"       # Video havolasi
    }
}

# ================== YORDAMCHI FUNKSIYALAR ==================
async def is_subscribed_all(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id                  # Foydalanuvchi ID sini olish
    for ch in CHANNELS:                                 # Har bir kanalni tekshirish
        try:
            member = await context.bot.get_chat_member(ch["id"], user_id) # A'zolik holati
            if member.status == "left":                 # Agar a'zo bo'lmasa
                return False                            # False (yo'q) qaytarish
        except Exception as e:
            print(f"SUB CHECK ERROR: {e}")              # Xatolikni konsolga chiqarish
            return False
    return True                                         # Hamma kanalda bo'lsa True (ha)

def subscribe_keyboard():
    buttons = []                                        # Tugmalar ro'yxati
    for i, ch in enumerate(CHANNELS, start=1):          # Har bir kanal uchun
        buttons.append([
            InlineKeyboardButton(f"🔗 {i}-kanalga obuna", url=ch["link"]) # Obuna tugmasi
        ])
    buttons.append([
        InlineKeyboardButton("📸 Instagram sahifamiz", url=INSTAGRAM_LINK) # Instagram tugmasi
    ])
    buttons.append([
        InlineKeyboardButton("✅ Tekshirish", callback_data="check_sub")    # Tekshirish tugmasi
    ])
    return InlineKeyboardMarkup(buttons)                # Tugmalarni klaviatura qilib qaytarish

# ================== HANDLERLAR ==================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_subscribed_all(update, context):    # Obunani tekshirish
        await update.message.reply_text(
            "🛑 Botdan foydalanish uchun obuna bo‘ling!", # Ogohlantirish matni
            reply_markup=subscribe_keyboard()           # Tugmalarni yuborish
        )
        return
    await update.message.reply_text("👋 Xush kelibsiz! Kino kodini yuboring (Masalan: 1 yoki 181)") # Start xabari

async def check_sub_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query                       # Bosilgan tugma so'rovi
    if await is_subscribed_all(update, context):        # Obunani tekshirish
        await query.message.edit_text("✅ Rahmat! Endi kino kodini yuboring:") # Xabarni tahrirlash
        await query.answer()                            # So'rovga javob (yuklanishni to'xtatish)
    else:
        await query.answer("❌ Hali obuna bo‘lmadingiz!", show_alert=True) # Bildirishnoma chiqarish

async def get_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_subscribed_all(update, context):    # Obunani tekshirish
        await update.message.reply_text("🚫 Avval obuna bo‘ling!", reply_markup=subscribe_keyboard())
        return
    code = update.message.text.strip().upper()          # Yuborilgan kodni olish
    if code in movies:                                  # Agar kod bazada bo'lsa
        m = movies[code]                                # Kino ma'lumotlarini olish
        info = f"🎬 {m['title']} ({m['year']})\n⭐ {m['rating']}\n📝 {m['plot']}" # Matn tayyorlash
        await update.message.reply_text(info)           # Ma'lumotni yuborish
        await update.message.reply_video(video=m["video"], supports_streaming=True) # Videoni yuborish
    else:
        await update.message.reply_text("❌ Bunday kodli kino topilmadi.") # Topilmasa xabar berish

# ================== MAIN ==================
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build() # Botni token orqali yaratish
    app.add_handler(CommandHandler("start", start))     # /start buyrug'i uchun
    app.add_handler(CallbackQueryHandler(check_sub_callback, pattern="^check_sub$")) # Tekshirish uchun
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_movie)) # Kino kodlari uchun
    print("🤖 Bot ishga tushdi...")                      # Terminalda holatni ko'rsatish
    app.run_polling()                                   # Botni tinimsiz ishlash rejimi

if __name__ == "__main__":                              # Agar fayl to'g'ridan-to'g'ri ishlasa
    main()                                              # Asosiy funksiyani chaqirish
