# فجوة · صفحة التسجيل (يناير 2027)

صفحة تسجيل ثابتة لدورتين: **دورة التسويق المتكاملة** و **AI Marketing**.
HTML + CSS + JS بملف واحد (`index.html`)، بدون أي build. الخط Readex Pro من Google Fonts.

## شو بتعدّل عادةً

| بدك تغيّر | وين |
|---|---|
| رابط Google Form | `index.html` ← ابحث عن `const FORM_VIEW = ""` وحط رابط `.../viewform` بين علامتي التنصيص. الصفحة بتضمّن النموذج تلقائيًا وبتفعّل زر «افتح النموذج مباشرة». |
| النصوص العربية | مباشرة داخل HTML. |
| النصوص الإنجليزية | كائن `EN` داخل `<script>` (نفس المفاتيح `data-i18n`). |
| نبذة المدرّبين | العنصر `tr.k.b` و `tr.x.b` (عربي بالـHTML، إنجليزي بكائن `EN`). |
| الشعار | `assets/logo-blue.png` و `assets/logo-white.png` (مقصوصين من دليل الهوية). |

## تشغيل محلي

```
python -m http.server 4188
```
وافتح http://localhost:4188 — وللإنجليزي: `?lang=en`.

## النشر على GitHub Pages

1. ارفع محتوى هالمجلد على مستودع (فرع `main`).
2. Settings ← Pages ← Source: *Deploy from a branch* ← `main` / `(root)`.
3. بعد النشر: `python make_qr.py <الرابط>` بيطلع `qr-fajwa.png` و `qr-fajwa.svg`.
