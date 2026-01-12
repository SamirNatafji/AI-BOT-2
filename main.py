import discord
import os
import time
import asyncio
from groq import Groq
from dotenv import load_dotenv

# تحميل متغيرات البيئة من ملف .env
load_dotenv()

# إعداد البوت مع الصلاحيات اللازمة
intents = discord.Intents.default()
intents.message_content = True  # لقراءة محتوى الرسائل
bot = discord.Client(intents=intents)

# إعداد Groq API
client = Groq(api_key=os.getenv('GROQ_API_KEY'))

# الحصول على Channel ID من متغيرات البيئة
CHANNEL_ID = int(os.getenv('CHANNEL_ID', 0)) if os.getenv('CHANNEL_ID') else None

# قاموس لتتبع وقت آخر استخدام لكل مستخدم (لمنع السبام)
cooldowns = {}
processing = set()  # لتتبع الرسائل المعالجة

# كلمات محظورة فقط (الكلمات السيئة جداً)
BANNED_WORDS = ["طيزي", "خرا", "سب", "حل عن"]

def contains_bad_words(text):
    """التحقق من وجود كلمات محظورة فقط"""
    text_lower = text.lower()
    return any(word in text_lower for word in BANNED_WORDS)

@bot.event
async def on_ready():
    print(f'البوت جاهز! تم تسجيل الدخول كـ {bot.user}')

@bot.event
async def on_message(message):
    # تجاهل الرسائل من البوتات الأخرى
    if message.author.bot:
        return

    # التحقق من أن الرسالة في الـ Channel المحدد (إذا كان معرفاً)
    if CHANNEL_ID and message.channel.id != CHANNEL_ID:
        return

    # منع معالجة نفس الرسالة مرتين
    if message.id in processing:
        return
    
    processing.add(message.id)

    try:
        # استخدام محتوى الرسالة كاملاً كـ prompt
        user_prompt = message.content.strip()
        if not user_prompt:
            return
        
        prompt = f"""أنت مساعد ذكي وودود جداً.
أجب على الأسئلة بطريقة مباشرة وودية.
كن مفيداً وعملياً في إجاباتك.
استخدم اللغة العربية فقط.

السؤال: {user_prompt}"""

        user_id = message.author.id
        current_time = time.time()

        # فحص الـ cooldown (10 ثوانٍ)
        if user_id in cooldowns and current_time - cooldowns[user_id] < 10:
            remaining = int(10 - (current_time - cooldowns[user_id]))
            await message.channel.send(f"يرجى الانتظار {remaining} ثانية قبل إرسال رسالة أخرى.")
            processing.discard(message.id)
            return

        # تحديث وقت آخر استخدام
        cooldowns[user_id] = current_time

        # محاولة الاتصال بـ Groq API
        try:
            chat_completion = client.chat.completions.create(
                messages=[{
                    "role": "user",
                    "content": prompt
                }],
                model="llama-3.3-70b-versatile",
                max_tokens=500,
                temperature=0.5
            )
            
            reply = chat_completion.choices[0].message.content.strip()
            
            # التحقق من الكلمات المحظورة
            if contains_bad_words(reply):
                print(f"تم حذف رسالة تحتوي على كلمات محظورة: {reply[:100]}")
                reply = "شكراً على سؤالك! ولكن أنا هنا فقط لتقديم مساعدة احترافية وودية. كيف يمكنني مساعدتك؟"
            
            # تقسيم الرد إذا كان طويلًا
            if len(reply) > 2000:
                reply = reply[:1997] + "..."
            
            await message.channel.send(reply)

        except Exception as e:
            error_msg = str(e)
            print(f"خطأ في Groq: {error_msg}")
            await message.channel.send("عذراً، حدث خطأ تقني. حاول مرة أخرى.")

    finally:
        # إزالة الرسالة من قائمة المعالجة
        processing.discard(message.id)

# تشغيل البوت
TOKEN = os.getenv('DISCORD_TOKEN')
if not TOKEN:
    raise ValueError("خطأ: DISCORD_TOKEN لم يتم تعيينه في متغيرات البيئة")
bot.run(TOKEN)
