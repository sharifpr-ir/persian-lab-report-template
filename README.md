<div dir="rtl">

# قالب لاتک گزارش آزمایشگاه به فارسی

قالب آماده برای گزارش آزمایشگاه درس‌های فیزیک، مکانیک، برق و شیمی. یک آزمایش ساده آونگ از داده خام تا نتیجه نهایی حل شده است تا ببینید هر بخش چه شکلی دارد. هر بخش یک کادر «راهنما» دارد که می‌گوید آنجا چه باید نوشت.

نمونه خروجی: [main.pdf](main.pdf)

![نمونه صفحه‌ها](preview.png)

## چه چیزی دارد؟

- جدول داده با عدم قطعیت و رقم‌های هم‌تراز
- نمودار خط برازش که داخل خود لاتک رسم می‌شود
- نمونه محاسبه عدم قطعیت از شیب خط
- بخش بحث که اندازه هر خطا را با عدد می‌گوید
- برنامه کوتاه `analysis.py` که عددهای جدول و نتیجه را از فایل داده می‌سازد

داده‌های نمونه ساختگی هستند. آن‌ها را با داده خودتان عوض کنید.

## شروع در Overleaf

۱. وارد حساب Overleaf شوید و این پیوند را بزنید. یک نسخه از قالب با کامپایلر درست در حساب شما ساخته می‌شود:

**[باز کردن قالب در Overleaf](https://www.overleaf.com/docs?snip_uri=https://github.com/sharifpr-ir/persian-lab-report-template/archive/refs/heads/main.zip&engine=xelatex&main_document=main.tex&snip_name=persian-lab-report-template)**

۲. نام درس، گروه و تاریخ را در `settings.tex` عوض کنید.

اگر پیوند باز نشد، فایل‌ها را با دکمه Code و سپس Download ZIP بگیرید، در Overleaf گزینه New Project و سپس Upload Project را بزنید و Compiler را روی XeLaTeX بگذارید.

## حساب کردن عددها

داده خودتان را در `data/pendulum.csv` بنویسید و برنامه را اجرا کنید. فقط پایتون لازم است و هیچ بسته دیگری نمی‌خواهد.

</div>

```
python analysis.py
latexmk -xelatex main.tex
```

<div dir="rtl">

## پیش از تحویل

- همه دستورهای `\guide` را پاک کنید.
- بررسی کنید عددهای متن، جدول و نمودار یکی باشند.
- این قالب، قالب رسمی هیچ دانشگاهی نیست. اگر استاد شما شیوه‌نامه دارد، همان مهم‌تر است.

برای گزارش کامل پروژه، [قالب گزارش پروژه مهندسی](https://github.com/sharifpr-ir/persian-engineering-report-template) را ببینید.

کد قالب آزاد است (مجوز MIT). قلم وزیرمتن مجوز OFL دارد که در پوشه `fonts` آمده است. این قالب را تیم [شریف پروژه](https://sharifpr.ir/) با کمک دستیار هوش مصنوعی ساخته است.

</div>

## English

**[Open in Overleaf](https://www.overleaf.com/docs?snip_uri=https://github.com/sharifpr-ir/persian-lab-report-template/archive/refs/heads/main.zip&engine=xelatex&main_document=main.tex&snip_name=persian-lab-report-template)**

A Persian (right-to-left) LaTeX template for lab reports in physics and engineering courses. A worked pendulum experiment shows every section: raw data table with uncertainties, a line fit drawn with pgfplots, propagation of uncertainty, and a discussion that sizes each error. The small Python script recomputes the table and the result from the CSV file. The example data are invented. Compile with XeLaTeX. Not an official template of any university. Code: MIT. Vazirmatn font: SIL OFL.
