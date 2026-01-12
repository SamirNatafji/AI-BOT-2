# خطوات نشر البوت على Railway 🚀

## المتطلبات:
1. حساب GitHub (مجاني)
2. حساب Railway (مجاني بـ $5 شهرياً)
3. Groq API Key و Discord Token

---

## **الخطوة 1️⃣: رفع الكود على GitHub**

### أ) فتح PowerShell في مجلد المشروع:
```powershell
cd c:\Users\Samir\Desktop\AI Bot
```

### ب) تهيئة Git:
```powershell
git init
git add .
git commit -m "Initial commit - Discord AI Bot"
```

### ج) إنشء مستودع على GitHub:
1. اذهب إلى https://github.com/new
2. أنشئ مستودع جديد باسم `discord-ai-bot` (أي اسم تريده)
3. اختر **Public** (حتى يعمل مع Railway)
4. **لا تختر** "Add .gitignore" أو "Add README"
5. اضغط **Create repository**

### د) ربط المستودع المحلي:
```powershell
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/discord-ai-bot.git
git push -u origin main
```
**استبدل `YOUR_USERNAME` بـ اسم GitHub الخاص بك**

---

## **الخطوة 2️⃣: إعداد Railway**

### أ) تسجيل الدخول:
1. اذهب إلى https://railway.app
2. اضغط **Sign Up** وسجل عبر GitHub

### ب) إنشء مشروع جديد:
1. اضغط **+ New Project**
2. اختر **Deploy from GitHub**
3. اختر حسابك على GitHub
4. اختر المستودع `discord-ai-bot`

### ج) تعيين المتغيرات:
1. بعد النشر، اذهب إلى **Variables**
2. أضف:
   - `DISCORD_TOKEN`: ضع Discord Token الخاص بك
   - `GROQ_API_KEY`: ضع Groq API Key الخاص بك
   - `CHANNEL_ID`: ضع معرّف القناة التي تريد أن يرد البوت فيها (اختياري - إذا تركته فارغاً سيرد في جميع القنوات)

---

## **الخطوة 3️⃣: النشر التلقائي**

✅ Railway سيشغل البوت تلقائياً بعد النشر!

عند أي تحديث على GitHub:
```powershell
git add .
git commit -m "Update bot"
git push
```
Railway سينشر التحديثات تلقائياً! 🚀

---

## **ملاحظات مهمة:**
- ⚠️ **لا تشارك** API Keys أو Tokens في الكود
- ✅ استخدم `.env` محلياً و Variables في Railway
- ✅ Railway يوفر 5 دولار شهري مجاني
- ✅ البوت سيعمل 24/7 على Railway

---

## استكشاف الأخطاء:
- اذهب إلى **Deployments** لرؤية السجلات
- تحقق من **Variables** أن البيانات صحيحة
- تأكد من الـ Procfile موجود

🎉 **تم! البوت الآن على السحابة!**
