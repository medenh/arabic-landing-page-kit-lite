<div dir="rtl">

# Arabic Landing Page Kit Lite

[English](../README.md) · **العربية** · [Español](README.es.md) · [简体中文](README.zh-CN.md)

نقطة بداية مجانية وقابلة للتعديل لبناء صفحة هبوط عربية لشركة خدمات. حوّل ملخصًا صغيرًا بصيغة JSON إلى صفحة ثابتة على جهازك، أو استخدم المهارة المرفقة داخل Codex أو Claude Code.

**[دليل المشروع (بالإنجليزية)](https://medenh.github.io/arabic-landing-page-kit-lite/) · [العرض التجريبي بالعربية](https://medenh.github.io/arabic-landing-page-kit-lite/demo/) · [تنزيل Lite المجانية (ZIP)](https://github.com/medenh/arabic-landing-page-kit-lite/archive/refs/heads/main.zip)**

تتضمن Lite تصميمًا واحدًا متجاوبًا من اليمين إلى اليسار، ومولّد Python، ومثالًا خياليًا. الصفحة الناتجة عربية؛ لغات الدليل الأربع لشرح الاستخدام، وليست أربعة قوالب بلغات مختلفة.

![مثال الصفحة العربية على الكمبيوتر](images/demo-desktop.jpg)

[معاينة الهاتف](images/demo-mobile.jpg) · [ملف الصفحة المرفقة لفتحه محليًا](../skills/arabic-landing-page-kit-lite/examples/ready-site/index.html)

## جرّبها على جهازك

نزّل المستودع أو استنسخه، وافتح الطرفية من مجلده الرئيسي. تحتاج إلى Python 3.9 أو أحدث ومتصفح حديث. المولّد يستخدم مكتبة Python القياسية، دون تثبيت حزم أو توفير مفتاح API.

</div>

```sh
python3 skills/arabic-landing-page-kit-lite/scripts/build_page.py --brief skills/arabic-landing-page-kit-lite/examples/brief.json --output work/my-page
```

<div dir="rtl">

افتح `work/my-page/index.html` في المتصفح. يجب أن يكون مجلد الناتج جديدًا؛ لا يستبدل المولّد مجلدًا موجودًا. عدّل نسخة من [ملخص المثال](../skills/arabic-landing-page-kit-lite/examples/brief.json)، ثم ولّد مجلدًا آخر. احتفظ بملفات HTML وCSS وJavaScript الناتجة معًا.

تشمل الصفحة مقدمة، ومن خدمة إلى ست خدمات، ومن خطوة إلى أربع خطوات للعمل، ونموذج معاينة للتواصل. يتحقق النموذج من الطلب ويتيح نسخه أو تنزيله محليًا. لا يرسل الطلب ولا يتضمن خادمًا أو CRM أو قاعدة بيانات للعملاء. النشاط في المثال خيالي؛ احتفظ بإفصاح العرض التجريبي عند عرضه كنموذج أعمال.

## استخدم المهارة

انسخ مجلد [`skills/arabic-landing-page-kit-lite`](../skills/arabic-landing-page-kit-lite) **كاملًا** إلى أحد المسارين داخل مشروعك:

| المضيف | مسار التثبيت | الاستدعاء |
|---|---|---|
| Codex | `.agents/skills/arabic-landing-page-kit-lite/` | `$arabic-landing-page-kit-lite` |
| Claude Code | `.claude/skills/arabic-landing-page-kit-lite/` | `/arabic-landing-page-kit-lite` |

طلب مقترح: «استخدم المهارة لبناء صفحة عربية لنشاط الخدمات من الملخص الذي أقدمه. لا تختلق ادعاءات، ووضّح أن نموذج التواصل معاينة محلية». اشتراك المضيف منفصل؛ يمكنك تشغيل المولّد دون اشتراك AI.

## الفرق عن الحزمة الكاملة

| | Lite المجانية | الحزمة الكاملة 1.2 |
|---|---|---|
| التصميم | نقطة بداية عربية واحدة جديدة | قوالب Stone وInk وStudio |
| سير العمل | ملخص صغير ومولّد محلي | ملخص موسع ومولّد وأداة تحقق |
| الموارد | مثال خيالي وهذه الأدلة | أمثلة ومراجع وأصول إضافية |
| التواصل | معاينة محلية فقط | معاينة ووجهات تواصل قابلة للإعداد |

[شراء Arabic Landing Page Kit الكاملة من Gumroad](https://ahmediscape.gumroad.com/l/arabic-landing-page-kit?utm_source=github&utm_medium=repository&utm_campaign=lite&utm_content=readme_ar): **49 دولارًا أمريكيًا للفرد**، لمستخدم واحد محدد، أو **149 دولارًا أمريكيًا للوكالة**، حتى خمسة مستخدمين داخليين في جهة شراء واحدة. النسختان المدفوعتان لهما الملفات الوظيفية نفسها، ويُسمح بتسليم المواقع النهائية للعملاء وفق الترخيص التجاري المرفق.

**مشروع مجاني آخر:** [Google Ads Workflow Kit Lite](https://github.com/medenh/google-ads-workflow-kit-lite) مهارة للمراجعة اليدوية لعبارات البحث، مع مثال خيالي محلول.

## الترخيص

هذا المستودع التجريبي مرخّص برخصة [MIT](../LICENSE)، ويشمل الاستخدام التجاري مع الاحتفاظ بالإشعار المطلوب. للحزمة المدفوعة ترخيص تجاري مستقل، وشراؤها اختياري. لا يشمل أي إصدار استضافة أو نطاقًا أو اشتراك AI أو وعدًا بنتائج تجارية. راجع المحتوى الفعلي وإعداد التواصل قبل نشر موقع عميل.

</div>
