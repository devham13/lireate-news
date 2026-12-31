# Cover collage-v1 QA

- **cover_style:** collage-v1
- **headline:** Проект без разрешения
- **highlight:** разрешения

## Automated
- PASS: cover.png (860, 400)
- PASS: preview 396x300
- PASS: cover-small.png (350, 163)
- PASS: inline-01.png (1200, 675)
- PASS: inline-02.png (1200, 675)
- PASS: inline-03.png (1200, 675)
- PASS: inline count 3 (не больше 3)
- PASS: layout_check Chromium
- PASS: alt у cover и inline-01..03
- PASS: цифры 1294, 1301, 30 дней есть в article.html
- PASS: renderer html_chromium collage-v1
- PASS: collage gate script

## Visual
- PASS: cover.png — заголовок «Проект без разрешения», highlight «разрешения», sticky «ст. 1294», слоты без наложений
- PASS: inline-01 process — порядок фиксация → договор → сравнение → претензия
- PASS: inline-02 bad_good — слабый и сильный пакет документов
- PASS: inline-03 checklist — сверка прав до претензии
