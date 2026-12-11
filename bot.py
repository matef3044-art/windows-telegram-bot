import os
import logging
from telegram import Update
from telegram.ext import (
    Application, CommandHandler, MessageHandler, filters, ContextTypes
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

TOKEN = os.getenv("BOT_TOKEN")

SHORTCUTS = {
    "Win + E": "فتح مستكشف الملفات (File Explorer)",
    "Win + D": "إظهار سطح المكتب / إخفاء النوافذ",
    "Win + L": "قفل الجهاز",
    "Win + I": "فتح الإعدادات (Settings)",
    "Win + R": "فتح نافذة Run",
    "Win + V": "سجل الحافظة (Clipboard History)",
    "Win + Shift + S": "لقطة شاشة (Snipping Tool)",
    "Ctrl + Shift + Esc": "فتح مدير المهام (Task Manager)",
    "Alt + Tab": "التنقل بين البرامج المفتوحة",
    "Alt + F4": "إغلاق البرنامج الحالي",
    "Ctrl + C / V / X": "نسخ / لصق / قص",
    "Ctrl + Z / Y": "تراجع / إعادة",
}

CMD_COMMANDS = {
    "dir": "عرض محتويات الفولدر الحالي",
    "cd": "الانتقال بين الفولدرات",
    "mkdir": "إنشاء فولدر جديد",
    "copy": "نسخ ملف",
    "del": "حذف ملف",
    "cls": "مسح شاشة CMD",
    "ipconfig": "عرض إعدادات الشبكة وعنوان IP",
    "ping": "اختبار الاتصال بموقع أو جهاز",
    "tasklist": "عرض البرامج الشغالة",
    "systeminfo": "معلومات عن النظام",
}

QUIZ = [
    ("إيه الاختصار اللي بيفتح مدير المهام؟", "Ctrl + Shift + Esc"),
    ("إيه الاختصار اللي بيقفل الجهاز؟", "Win + L"),
    ("إيه الأمر اللي بيعرض عنوان IP في CMD؟", "ipconfig"),
    ("إيه الاختصار اللي بيفتح مستكشف الملفات؟", "Win + E"),
    ("إيه الأمر اللي بيعرض محتويات الفولدر في CMD؟", "dir"),
]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً! أنا بوت مساعد لمادة نوافذ (Windows) 👋\n"
        "اكتب /help عشان تشوف الأوامر."
    )


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "الأوامر المتاحة:\n"
        "/start - بداية\n"
        "/help - المساعدة\n"
        "/shortcuts - اختصارات ويندوز المفيدة\n"
        "/cmd - أوامر CMD الأساسية\n"
        "/quiz - سؤال عشوائي لاختبار نفسك\n"
        "/about - عن البوت"
    )


async def shortcuts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "⌨️ اختصارات ويندوز:\n\n"
    text += "\n".join(f"{k} : {v}" for k, v in SHORTCUTS.items())
    await update.message.reply_text(text)


async def cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "💻 أوامر CMD الأساسية:\n\n"
    text += "\n".join(f"{k} : {v}" for k, v in CMD_COMMANDS.items())
    await update.message.reply_text(text)


async def quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    import random
    question, answer = random.choice(QUIZ)
    context.user_data["answer"] = answer
    await update.message.reply_text(f"❓ {question}\n\nاكتب إجابتك.")


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "بوت تلجرام تعليمي لمادة نوافذ، مكتوب بلغة Python "
        "باستخدام مكتبة python-telegram-bot."
    )


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    expected = context.user_data.pop("answer", None)
    if expected is None:
        await update.message.reply_text("مفهمتش 😅 جرب /help")
        return
    user_answer = update.message.text.strip().lower()
    if user_answer == expected.lower():
        await update.message.reply_text("✅ إجابة صحيحة! جرب /quiz تاني.")
    else:
        await update.message.reply_text(f"❌ غلط. الإجابة الصح: {expected}")


def main():
    if not TOKEN:
        raise SystemExit("لازم تحدد متغير البيئة BOT_TOKEN قبل التشغيل.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("shortcuts", shortcuts))
    app.add_handler(CommandHandler("cmd", cmd))
    app.add_handler(CommandHandler("quiz", quiz))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    app.run_polling()


if __name__ == "__main__":
    main()
