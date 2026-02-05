from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8326585523:AAGgzPc2iywtc_SeFEmYcfwyy5dLqYijhMM"

MODS = {
    "action and stuff 1.9": "https://t.me/Minecraft1273/26",
    "horror-survival-add-on": "https://t.me/Minecraft1273/14",
    "friend exe add-on": "https://t.me/Minecraft1273/16",
    "the end add-on": "https://t.me/Minecraft1273/18",
    "scp foundation add-on": "https://t.me/Minecraft1273/20",
    "lunar moon add-on": "https://t.me/Minecraft1273/22",
    "scp-survival add-on": "https://t.me/Minecraft1273/24",
    "biomes o plenty": "https://t.me/Minecraft1273/27",
    "mistwalkers": "https://t.me/Minecraft1273/29",
    "التحليل السريع": "https://t.me/Minecraft1273/31",
    "قلوب الجافا": "https://t.me/Minecraft1273/32",
    "الضرب متل الجافا": "https://t.me/Minecraft1273/33"
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أهلاً بك! اكتب اسم المود وسأرسل لك الرابط فوراً.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_msg = update.message.text.lower().strip()
    if user_msg in MODS:
        file_url = MODS[user_msg]
        try:
            await update.message.reply_document(document=file_url, caption=f"تفضل ملف: {user_msg.upper()}")
        except:
            await update.message.reply_text(f"تفضل الرابط:\n{file_url}")
    else:
        await update.message.reply_text("المود لسه مش متوفر")

if __name__ == '__main__':
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("البوت شغال الآن..")
    app.run_polling()
    