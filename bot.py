import os
import yt_dlp
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

BOT_TOKEN = os.getenv("BOT_TOKEN")

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📥 Send me an Instagram Reel/Post URL and I'll download it for you."
    )


async def download_instagram(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()

    if "instagram.com" not in url:
        await update.message.reply_text(
            "❌ Please send a valid Instagram Reel/Post URL."
        )
        return

    status = await update.message.reply_text("⏳ Downloading...")

    try:
        ydl_opts = {
            "outtmpl": f"{DOWNLOAD_DIR}/%(id)s.%(ext)s",
            "format": "best",
            "quiet": True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        await status.edit_text("📤 Uploading video...")

        with open(filename, "rb") as video:
            await update.message.reply_video(video=video)

        if os.path.exists(filename):
            os.remove(filename)

        await status.delete()

    except Exception as e:
        await status.edit_text(f"❌ Error:\n{str(e)}")


def main():
    if not BOT_TOKEN:
        print("ERROR: BOT_TOKEN environment variable not found!")
        return

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            download_instagram
        )
    )

    print("🤖 Bot is running...")

    app.run_polling()


if __name__ == "__main__":
    main()