# Promotion checklist — L146 kak-sostavit-pretenziyu-za-nezakonnoe-ispolzovanie-tovarnogo-znaka

Дата публикации: TBD  
Live URL: {LIREATE_PUBLIC_SITE_URL}/kak_sostavit_pretenziyu_za_nezakonnoe_ispolzovanie_tovarnogo_znaka/

## Сразу после live

- [ ] Открыть live URL — title, excerpt, featured image, FAQ
- [ ] View source — JSON-LD BlogPosting + FAQPage
- [ ] Проверить internal links из статьи (200)
- [ ] Яндекс.Вебмастер / GSC — URL отправлен (если настроено)

## Соцсети / каналы

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Пост: hook + ссылка + 1 факт из статьи | ☐ |
| VK / Max | Адаптировать под ЦА | ☐ |

## Snippet для Telegram (черновик)

```
Составляете претензию по товарному знаку сами? Пять блоков: право, факты, доказательства, требования, отправка.

• Свидетельство и МКТУ в шапке
• Эпизоды по ст. 1484 со скриншотами
• Срок 30 дней после п. 5.1 ст. 1252

Читать: {LIREATE_PUBLIC_SITE_URL}/kak_sostavit_pretenziyu_za_nezakonnoe_ispolzovanie_tovarnogo_znaka/
```

## Перелинковка

- [ ] L146↔L78/L02/L79/L27/L74 — writer; **2** авто interlinker в L146 (→ L78 «незаконное использование…», → L06 «классы МКТУ»)
- [ ] После live — перезапустить interlinker при появлении новых inbound-якорей

## Метрики (7 дней)

- [ ] Metrika / GA4 — goal `blog_read`
- [ ] Позиция primary query (ручная проверка)

## Notes

Indexer (2026-12-16): `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL` (--article-dir в CLI не поддерживается) — **2** авто в L146; глобально **35** opportunities, правки в **26** чужих `article.html` **откачены** к `main`. `memory/blog/llms.txt` — L146 и L145 в начале Blog Articles. CRON INSERT не выполнялся.