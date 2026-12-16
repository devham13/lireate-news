# Promotion checklist — L145 prishlo-neskolko-pretenziy-za-foto-chto-delat

Дата публикации: TBD  
Live URL: {LIREATE_PUBLIC_SITE_URL}/prishlo_neskolko_pretenziy_za_foto_chto_delat/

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
Несколько претензий за одни и те же фото? Сначала матрица URL и файлов, не оплата по каждому конверту.

• Объекты и эпизоды в одной таблице
• Общий пакет лицензий и доказательств
• Ответ с подразделами без признания долга

Читать: {LIREATE_PUBLIC_SITE_URL}/prishlo_neskolko_pretenziy_za_foto_chto_delat/
```

## Перелинковка

- [ ] L145↔L86/L121 — writer; interlinker авто в L145 — **0**
- [ ] После live — при необходимости inbound на «несколько претензий за фото»

## Метрики (7 дней)

- [ ] Metrika / GA4 — goal `blog_read`
- [ ] Позиция primary query (ручная проверка)

## Notes

Indexer (2026-12-16): `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL` (--article-dir в CLI не поддерживается) — **0** авто в L145; глобально **35** opportunities, **32** вставки; правки вне L145/L146 **откачены** к `main`. `memory/blog/llms.txt` — L145 и L146 в начале секции Blog Articles (`{LIREATE_PUBLIC_SITE_URL}`). `memory/blog/lireate-site/` и `interlink-suggestions.json` не менялись в ветке (state на main). CRON INSERT не выполнялся.