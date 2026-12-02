# Promotion checklist — L93 pretenziya-pravoobladatelya-na-wildberries-deystviya-prodavtsa

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/pretenziya_pravoobladatelya_na_wildberries_deystviya_prodavtsa/` (подтвердить после INSERT на хостинге)  
Рубрика: Бизнес (`category_id=15`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=15`

Excalibur создаёт этот файл после `✅ ARTICLE OK` (до или после выкладки на Lireate /news).

## Сразу после [REDACTED]

- [ ] Открыть live URL — title, excerpt, featured image, FAQ
- [ ] View source — JSON-LD BlogPosting + FAQPage (`schema.jsonld`)
- [ ] Проверить internal links из статьи (200): L75, L79, L86, L74, L94, L92
- [ ] Яндекс.Вебмастер / GSC — URL отправлен (если настроено)
- [ ] Выложить `llms.txt` / `llms-full.txt` в корень сайта (артефакты в каталоге статьи и `memory/blog/lireate-site/`)

## Соцсети / каналы (из conversion-tracking-map)

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Пост: hook + ссылка + 1 факт из статьи | ☐ |
| VK / Max | Адаптировать под ЦА (селлеры WB) | ☐ |
| Email / рассылка | Если есть в conversion map | ☐ |

## Snippet для Telegram (черновик)

```
Жалоба в ЛК WB и письмо с компенсацией — два трека: 10 дней суммарно на ответ в цифровом арбитраже, WB деньги заявителю не взыскивает.

• Разведите объект: ТЗ, фото, текст, патент
• Документы поставщика — по артикулу, не «товар оригинальный»
• На Ozon — отдельный маршрут L94

Читать: {LIREATE_PUBLIC_SITE_URL}/pretenziya_pravoobladatelya_na_wildberries_deystviya_prodavtsa/
```

## Перелинковка

- [ ] Кластер A50 ↔ A51: L93 ↔ L94 (WB vs Ozon)
- [ ] Денежная претензия по фото: L92 (структура расчёта), L76 (оспаривание)
- [ ] После [REDACTED] — перезапустить `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL`

## Метрики (7 дней)

- [ ] Metrika / GA4 — goal `blog_read` или из conversion map
- [ ] Позиция primary query «претензия правообладателя wildberries» (ручная проверка / Wordstat)

## Notes

Indexer (2026-12-02): interlinker `--apply` — **0** авто; ручные cross-links L93→L94 (intro + footer), footer→L92. llms: `memory/blog/llms.txt` + `lireate-site/llms.txt` (**94** записей); `lireate-site/llms-full.txt` — блок L93; копии llms в каталоге L93. Live [REDACTED]: **не выполнялся**.