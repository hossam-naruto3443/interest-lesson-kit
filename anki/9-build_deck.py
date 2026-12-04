# Builds interest_cards.apkg with genanki. Run: pip install genanki && python build_deck.py
import genanki

CSS = """
.card { font-family: 'Noto Naskh Arabic','Noto Kufi Arabic',Arial,sans-serif; font-size: 22px;
  direction: rtl; text-align: right; line-height: 1.8; color: #111; background: #fff; }
.eq { direction: ltr; text-align: center; font-family: Arial, sans-serif; font-size: 26px; color: #B45309; margin: 10px 0; }
"""
model = genanki.Model(
    1607392319, "Interest Arabic Basic",
    fields=[{"name": "Front"}, {"name": "Back"}],
    templates=[{
        "name": "Card 1",
        "qfmt": "{{Front}}",
        "afmt": "{{FrontSide}}<hr id=answer>{{Back}}",
    }],
    css=CSS,
)
deck = genanki.Deck(2059400110, "الفايدة البسيطة والمركبة")

cards = [
    ("إيه الفرق الأساسي بين الفايدة البسيطة والمركبة؟",
     "البسيطة بتتحسب دايمًا على <b>رأس المال الأصلي</b> بس.<br>المركبة بتتحسب على <b>الأصل + الفايدة المتجمعة</b> (فايدة على فايدة)."),
    ("اكتب قانون الفايدة البسيطة (I).",
     "<div class='eq'>I = P × r × t</div>الفايدة = رأس المال × المعدل × المدة"),
    ("اكتب قانون المبلغ النهائي بالفايدة البسيطة (A).",
     "<div class='eq'>A = P × (1 + r × t)</div>"),
    ("اكتب قانون المبلغ النهائي بالفايدة المركبة (A).",
     "<div class='eq'>A = P × (1 + r)<sup>t</sup></div>"),
    ("إيه معنى الرموز P و r و t و A؟",
     "P = رأس المال (المبلغ الأصلي)<br>r = معدل الفايدة السنوي (عشري: 10% = 0.10)<br>t = المدة بالسنين<br>A = المبلغ النهائي"),
    ("إزاي نحسب الفايدة نفسها (I) لو معانا A و P؟",
     "<div class='eq'>I = A − P</div>المبلغ النهائي ناقص رأس المال."),
    ("مثال: 10,000 جنيه بفايدة بسيطة 10% لمدة 5 سنين. المبلغ النهائي؟",
     "<div class='eq'>10,000 × (1 + 0.10 × 5) = 15,000</div>المبلغ النهائي <b>15,000 جنيه</b>، والفايدة 5,000 جنيه."),
    ("نفس المثال بفايدة مركبة (10,000 جنيه، 10%، 5 سنين). المبلغ النهائي؟",
     "<div class='eq'>10,000 × (1.10)<sup>5</sup> = 16,105.10</div>المبلغ النهائي <b>16,105.10 جنيه</b>، والفايدة 6,105.10 جنيه.<br>أكتر من البسيطة بـ 1,105.10 جنيه."),
    ("ليه المركبة بتسبق البسيطة بعد أول سنة؟",
     "في أول سنة هما متساويين. من السنة التانية المركبة بتحسب الفايدة على الأصل + فايدة السنة اللي فاتت، فالزيادة بتكبر كل سنة."),
    ("قاعدة الـ72: بتقول إيه؟",
     "مدة تضاعف المبلغ بالمركبة ≈ <b><bdi dir='ltr'>72 ÷ r</bdi></b> (r بالنسبة المئوية).<br>مثال: عند 10% تقريبًا 7.2 سنة."),
    ("لو الفايدة بتتركّب كل شهر، نعمل إيه في القانون؟",
     "نستخدم <b>معدل الشهر</b> (المعدل السنوي ÷ 12) و<b>عدد الشهور</b> بدل السنين. المعدل والمدة لازم بنفس الوحدة."),
]
for i, (f, b) in enumerate(cards):
    deck.add_note(genanki.Note(model=model, fields=[f, b], guid=genanki.guid_for("interest-lesson", i)))
genanki.Package(deck).write_to_file("interest_cards.apkg")
print(len(cards), "cards")
