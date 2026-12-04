# Interest Lesson Kit | الفايدة البسيطة والمركبة

درس كامل عن **الفايدة البسيطة والمركبة** (Simple vs Compound Interest) بالجنيه المصري، متعمل بأدوات مفتوحة المصدر من [creator-toolkit](https://github.com/hossam-naruto3443/creator-toolkit).

مثال الدرس: 10,000 جنيه، فايدة 10% سنويًا.

| الملف | إيه هو | الأداة |
|---|---|---|
| [`video/simple-vs-compound.mp4`](video/simple-vs-compound.mp4) | فيديو شرح 22 ثانية (720p): رسم بياني بيقارن النمو البسيط بالمركب على 10 سنين | [Manim](https://github.com/ManimCommunity/manim) |
| [`slides/slides.pdf`](slides/slides.pdf) | 9 سلايدات بالعربي (يمين لشمال) فيها أمثلة بالجنيه وجدول 5 سنين | [Marp CLI](https://github.com/marp-team/marp-cli) |
| [`handout/handout.pdf`](handout/handout.pdf) | ملخص ورقتين: الرموز والقوانين وجدول النتايج ونقط الامتحان | [Pandoc](https://github.com/jgm/pandoc) + Chrome للطباعة PDF |
| [`anki/interest_cards.apkg`](anki/interest_cards.apkg) | 11 كارت Anki عربي: القوانين والرموز ومثال محلول | [genanki](https://github.com/kerrickstaley/genanki) |
| [`mindmap/mindmap.html`](mindmap/mindmap.html) | خريطة ذهنية تفاعلية (افتحها في المتصفح) | [Markmap](https://github.com/markmap/markmap) |

## القوانين

- بسيطة: `A = P × (1 + r × t)`
- مركبة: `A = P × (1 + r)^t`

حيث P رأس المال، r المعدل السنوي (10% = 0.10)، t المدة بالسنين.

## النتايج (10,000 جنيه، 10%)

| السنة | بسيطة | مركبة |
|:-:|:-:|:-:|
| 1 | 11,000 | 11,000.00 |
| 2 | 12,000 | 12,100.00 |
| 3 | 13,000 | 13,310.00 |
| 4 | 14,000 | 14,641.00 |
| 5 | 15,000 | 16,105.10 |

## إزاي تعيد بناء أي ملف | How to rebuild

الخطوط المستخدمة: Noto Kufi Arabic و Noto Naskh Arabic (لازم تكون منزلة على الجهاز عشان العربي يتشكّل صح).

```bash
# Video (Manim Community 0.19 + LaTeX). Labels are LaTeX, Arabic stays in the documents.
cd video && manim -qm interest_scene.py InterestScene

# Slides (Marp CLI, needs Chrome)
cd slides && marp slides.md --pdf --allow-local-files -o slides.pdf

# Handout (Pandoc -> HTML -> Chrome print to PDF)
cd handout && pandoc handout.md -s -t html5 --css handout.css --self-contained -o handout.html \
  && google-chrome --headless=new --no-pdf-header-footer --print-to-pdf=handout.pdf handout.html

# Anki deck
cd anki && pip install genanki && python build_deck.py

# Mind map (Markmap CLI)
cd mindmap && markmap mindmap.md --offline --no-open -o mindmap.html
```

## ملاحظات

- الفيديو فيه أرقام وكلمات إنجليزي قصيرة بس، لأن شكل الحروف العربي جوه Manim مش مضمون. العربي كله في السلايدات والملخص والكروت والخريطة.
- كل الأرقام اتحسبت بنفس القانون وراجعتها: بعد 5 سنين بسيطة 15,000 ومركبة 16,105.10، وبعد 10 سنين 20,000 و25,937.42.
