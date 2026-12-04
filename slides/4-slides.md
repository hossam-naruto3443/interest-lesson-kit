---
marp: true
lang: ar
theme: default
paginate: true
size: 16:9
style: |
  section {
    direction: rtl;
    text-align: right;
    font-family: 'Noto Kufi Arabic', 'Noto Naskh Arabic', sans-serif;
    font-size: 30px;
    line-height: 1.7;
    background: #0F1724;
    color: #F1F5F9;
    padding: 50px 70px;
  }
  h1 { color: #FFB74D; font-size: 54px; }
  h2 { color: #4FC3F7; font-size: 42px; }
  strong { color: #FFB74D; }
  .ltr { direction: ltr; unicode-bidi: isolate; display: inline-block; }
  .eq { direction: ltr; text-align: center; font-family: 'DejaVu Sans', sans-serif; font-size: 40px; background: #1B2638; border-radius: 14px; padding: 10px 20px; margin: 14px 0; }
  .s { color: #4FC3F7; } .c { color: #FFB74D; }
  table { direction: rtl; margin: 0 auto; font-size: 28px; border-collapse: collapse; }
  table { width: 80%; }
  th, td { padding: 6px 22px; border: 1px solid #38465E; text-align: center; background: #131D2E !important; color: #F1F5F9 !important; }
  tr { background: #131D2E !important; }
  th { background: #1B2638 !important; color: #FFB74D !important; }
  section::after { color: #94A3B8; font-size: 22px; }
---

# الفايدة البسيطة والمركبة

مادة الرياضيات المالية

الفرق بين إن الفايدة تتحسب على **الأصل بس**، وإنها تتحسب على **الأصل + الفايدة اللي اتجمعت**

---

## الفكرة الأساسية

لما تحط فلوس في البنك، البنك بيدفعلك **فايدة**. ثلاث حاجات بس بتحكم الموضوع:

- **P** = رأس المال (المبلغ اللي بتبدأ بيه)
- **r** = معدل الفايدة السنوي (مثلًا <span class="ltr">10%</span> = 0.10)
- **t** = المدة بالسنين

والناتج النهائي بنسميه **A** = المبلغ بعد الفايدة

---

## الفايدة البسيطة

بتتحسب **دايمًا على رأس المال الأصلي**، فالفايدة كل سنة ثابتة.

<div class="eq s">I = P × r × t</div>
<div class="eq s">A = P × (1 + r × t)</div>

النمو **خط مستقيم**: نفس الزيادة كل سنة.

---

## الفايدة المركبة

الفايدة بتتضاف للأصل كل سنة، والسنة الجاية بتتحسب على **الأصل الجديد**. يعني فايدة على فايدة.

<div class="eq c">A = P × (1 + r) <sup>t</sup></div>

النمو **منحنى**: كل سنة الزيادة أكبر من اللي قبلها.

---

## مثال 1: 10,000 جنيه، فايدة <span class="ltr">10%</span>، 5 سنين

**بسيطة:**
<div class="eq s">10,000 × (1 + 0.10 × 5) = 15,000</div>

النتيجة: **15,000 جنيه**

**مركبة:**
<div class="eq c">10,000 × (1.10) <sup>5</sup> = 16,105.10</div>

النتيجة: **16,105.10 جنيه**

الفرق: **1,105.10 جنيه** زيادة للمركبة

---

## الجدول سنة بسنة (10,000 جنيه، <span class="ltr">10%</span>)

| السنة | بسيطة | مركبة |
|:--:|:--:|:--:|
| 1 | 11,000 | 11,000.00 |
| 2 | 12,000 | 12,100.00 |
| 3 | 13,000 | 13,310.00 |
| 4 | 14,000 | 14,641.00 |
| 5 | 15,000 | 16,105.10 |

أول سنة متساويين. بعد كده المركبة بتسبق.

---

## مثال 2: 20,000 جنيه، فايدة <span class="ltr">8%</span>، 3 سنين

**بسيطة:**
<div class="eq s">20,000 × (1 + 0.08 × 3) = 24,800</div>

النتيجة: **24,800 جنيه**

**مركبة:**
<div class="eq c">20,000 × (1.08) <sup>3</sup> = 25,194.24</div>

النتيجة: **25,194.24 جنيه**

الفرق: **394.24 جنيه**

---

## ليه الفرق بيكبر مع الوقت؟

بعد 10 سنين على 10,000 جنيه بفايدة <span class="ltr">10%</span>:

- بسيطة: **20,000** جنيه
- مركبة: **25,937.42** جنيه

كل ما **المدة** زادت أو **المعدل** زاد، الفرق بيكبر أسرع.

**قاعدة 72 التقريبية:** المبلغ بيتضاعف بالمركبة بعد حوالي <span class="ltr">72 ÷ r</span> سنة. عند <span class="ltr">10%</span>: حوالي 7.2 سنة.

---

## خد بالك في الامتحان

- السؤال لازم يقول **بسيطة** ولا **مركبة**
- حوّل النسبة لرقم عشري: <span class="ltr">8%</span> = 0.08
- المعدل والمدة لازم يكونوا بنفس الوحدة (سنوي مع سنين)
- لو الفايدة بتتركّب **كل شهر**: <span class="ltr">r</span> تبقى معدل الشهر، و <span class="ltr">t</span> عدد الشهور

**الفايدة** = <span class="ltr">A − P</span>  (المبلغ النهائي ناقص الأصل)
