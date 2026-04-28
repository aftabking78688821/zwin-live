import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler

# --- CONFIGURATION ---
TOKEN = "8624760414:AAFP8w59NmxWEw_Kg41innYrUreT2tju0So"
GAME_URL = "https://zwin-empire.vercel.app"file:///C:/Users/ALTAFKING/OneDrive/Desktop/ZWIN_CORE/index.html

async def start(update: Update, context):
    user = update.effective_user
    
    # Premium Button Styling
    keyboard = [
        [InlineKeyboardButton("🚀 LAUNCH Z-WIN APP", web_app=WebAppInfo(url=GAME_URL))],
        [InlineKeyboardButton("👥 Community", url="https://t.me/google"), 
         InlineKeyboardButton("🆘 Support", url="https://t.me/google")]
    ]
    
    # Rich Text Message
    message = (
        f"<b>👋 Welcome, {user.first_name}!</b>\n\n"
        f"💎 <b>Z-WIN PRO</b> is now live.\n"
        f"The most advanced gaming platform on Telegram.\n\n"
        f"✅ <b>Instant Withdrawals</b> (UPI/USDT)\n"
        f"✅ <b>Provably Fair</b> (Stake Logic)\n"
        f"✅ <b>24/7 Live Support</b>\n\n"
        f"<i>Click the button below to start winning...</i>"
    )
    
    await update.message.reply_photo(
        photo="https://cdn.pixabay.com/photo/2017/01/04/21/04/coins-1953353_1280.jpg",
        caption=message,
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print(">>> Z-WIN SYSTEM: ONLINE")
    app.run_polling()