# আবহাওয়া বট — সেটআপ গাইড (বাংলা)

## ⚠️ প্রথমেই এটা করুন
আপনার স্ক্রিনশটে একটা পুরনো টোকেন প্রকাশ পেয়ে গেছিল। এখনই:
1. **@BotFather**-কে মেসেজ দিন
2. `/mybots` → আপনার বট সিলেক্ট করুন
3. **API Token** → **Revoke current token**
4. নতুন টোকেন কপি করে রাখুন (এটা কারো সাথে শেয়ার করবেন না, শুধু Render-এ নিচের ধাপে ব্যবহার হবে)

---

## ধাপ ১: Render.com-এ অ্যাকাউন্ট খুলুন
- https://render.com এ যান
- GitHub দিয়ে সাইন আপ করুন (ফ্রি)

## ধাপ ২: কোড GitHub-এ আপলোড করুন
- GitHub-এ একটা নতুন repository বানান (যেমন নাম: `weather-bot`)
- এই ৩টা ফাইল আপলোড করুন: `bot.py`, `requirements.txt`, আর এই `README.md`

## ধাপ ৩: Render-এ নতুন Background Worker বানান
- Render Dashboard → **New** → **Background Worker**
- আপনার GitHub repo সিলেক্ট করুন
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `python bot.py`

## ধাপ ৪: টোকেন যোগ করুন (Environment Variable)
- Render-এ আপনার সার্ভিসের **Environment** ট্যাবে যান
- একটা নতুন variable যোগ করুন:
  - Key: `BOT_TOKEN`
  - Value: (BotFather থেকে পাওয়া আপনার নতুন টোকেন)
- **Save** করুন — Render নিজে থেকেই বট আবার চালু করবে

## ব্যস, শেষ!
এখন আপনার বট Telegram-এ ২৪ ঘণ্টা চালু থাকবে — কম্পিউটার বন্ধ থাকলেও।

---

## কমান্ডস
- `/start` — বট শুরু করে, সাহায্য মেসেজ দেখায়
- `/weather <শহর>` — ওই শহরের বর্তমান আবহাওয়া দেখায় (যেমন: `/weather Dhaka`)

## যদি বট কাজ না করে
- Render Dashboard-এ **Logs** ট্যাব চেক করুন, এরর মেসেজ দেখাবে
- `BOT_TOKEN` ঠিকভাবে বসানো হয়েছে কিনা আবার চেক করুন
- নিশ্চিত করুন টোকেনটা revoke করা পুরনোটা না, নতুনটা
