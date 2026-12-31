# Cover collage-v1 QA

- **cover_style:** collage-v1
- **headline:** Не указали автора: требования
- **highlight:** требования

## Automated
- PASS: cover.png (860, 400)
- PASS: preview 396x300
- PASS: cover-small.png (350, 163)
- PASS: inline-01.png (1200, 675)
- PASS: inline-02.png (1200, 675)
- PASS: inline-03 not created (specs have 2 layouts)
- PASS: meta cover_style collage-v1
- PASS: article.html lx-article-cover + 2 inline-collage figures
- PASS: alt cover / inline-01 / inline-02 осмысленные

## Visual
- PASS: cover.png — русский текст читаемый, слова не обрезаны («Не указали автора: требования», «имя автора», чипы авторство/имя/правки, строки подпись/редакция/согласие)
- PASS: inline-01.png — шаги 1–4 читаемые, подписи не обрезаны, порядок совпадает со статьёй (фиксация → права → исходник → просьба)
- PASS: inline-02.png — BAD/GOOD читаемые, чеклист имя/правки/согласие, слова не обрезаны
- PASS: цифры — на картинках нет сумм и номеров статей; шаги 1–4 соответствуют порядку в статье
- PASS: KIE/quad/PIL fallback не использовались

## Gate
- PASS: collage gate
- PASS: блокер обложки отсутствует
