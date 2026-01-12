# نشر البوت على Railway 🚀

## المتطلبات:
1. حساب Groq مجاني: https://console.groq.com
2. حساب Discord
3. حساب Railway: https://railway.app

## الخطوات:

### 1️⃣ احصل على Groq API Key:
- اذهب إلى https://console.groq.com
- سجل دخول أو سجل حساب جديد (مجاني)
- اضغط على "API Keys"
- انسخ API Key

### 2️⃣ احصل على Discord Token:
- اذهب إلى https://discord.com/developers/applications
- اضغط "New Application"
- اكتب اسم البوت
- اذهب إلى "Bot" → "Add Bot"
- تحت "TOKEN" اضغط "Copy"

### 3️⃣ نشر على Railway:
#### الطريقة الأولى (عبر GitHub):
1. ضع الملفات على GitHub (بدون `.env`)
2. اذهب إلى https://railway.app
3. سجل دخول عبر GitHub
4. اضغط "New Project"
5. اختر "Deploy from GitHub"
6. اختر مستودعك

#### الطريقة الثانية (عبر CLI):
```bash
npm install -g @railway/cli
railway login
railway link
railway up
```

### 4️⃣ تعيين متغيرات البيئة في Railway:
1. في لوحة التحكم Railway
2. اضغط على مشروعك
3. اذهب إلى "Variables"
4. أضف:
   - `GROQ_API_KEY`: ضع API Key من Groq
   - `DISCORD_TOKEN`: ضع Discord Token

### 5️⃣ أضف Procfile (اختياري):
```
web: python main.py
```

---

## ملاحظات:
- ✅ Groq مجاني تماماً وسريع جداً
- ✅ Railway يوفر 5 دولار شهرياً مجاني
- ✅ لا تشارك API Keys أو Tokens في الشفرة
- ✅ استخدم `.env` محلياً و Variables في Railway

## الأنماط المدعومة في Groq (مجاني):
- mixtral-8x7b-32768 (الأفضل)
- llama2-70b-4096
- gemma-7b-it

استمتع بـ AI مجاني! 🎉
