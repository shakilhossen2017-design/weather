import os
import logging
import requests
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)

# ---------- লগিং সেটআপ (এরর দেখতে সাহায্য করবে) ----------
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ---------- বট টোকেন (Environment Variable থেকে নেওয়া হবে, কোডে সরাসরি লেখা হবে না) ----------
BOT_TOKEN = os.environ.get("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "আসসালামু আলাইকুম! আমি একটা আবহাওয়া বট।\n\n"
        "ব্যবহার করুন:\n"
        "/weather <শহরের নাম>\n\n"
        "উদাহরণ: /weather Dhaka"
    )


async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "শহরের নাম দিন। উদাহরণ: /weather Dhaka"
        )
        return

    city = " ".join(context.args)
    await update.message.reply_text(f"'{city}' এর আবহাওয়া খুঁজছি...")

    try:
        # wttr.in একটা ফ্রি সার্ভিস, কোনো API key লাগে না
        url = f"https://wttr.in/{city}?format=%C+%t+(feels+like+%f)"
        response = requests.get(url, timeout=10)

        if response.status_code == 200 and "Unknown location" not in response.text:
            await update.message.reply_text(
                f"📍 {city} এর আবহাওয়া:\n{response.text.strip()}"
            )
        else:
            await update.message.reply_text(
                "শহরটা খুঁজে পাইনি। নাম ঠিক আছে কিনা দেখে আবার চেষ্টা করুন।"
            )
    except Exception as e:
        logger.error(f"Weather fetch error: {e}")
        await update.message.reply_text(
            "দুঃখিত, এখন আবহাওয়ার তথ্য আনতে সমস্যা হচ্ছে। একটু পরে আবার চেষ্টা করুন।"
        )


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    logger.error(f"Update {update} caused error: {context.error}")


def main():
    if not BOT_TOKEN:
        raise RuntimeError(
            "BOT_TOKEN পাওয়া যায়নি! Environment variable হিসেবে BOT_TOKEN সেট করুন।"
        )

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("weather", weather))
    app.add_error_handler(error_handler)

    logger.info("বট চালু হচ্ছে...")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
