# Promotion checklist — L89 kak-dokazat-avtorstvo-i-isklyuchitelnoe-pravo-v-sude

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/kak_dokazat_avtorstvo_i_isklyuchitelnoe_pravo_v_sude/` (подтвердить после INSERT на хостинге)  
Рубрика: Авторское право (`category_id=8`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=8`

Excalibur создаёт этот файл после `✅ ARTICLE OK` (до или после выкладки на Lireate /news).

## Сразу после publish

- [ ] Открыть live URL — title, excerpt, featured image, FAQ
- [ ] View source — JSON-LD BlogPosting + FAQPage (`schema.jsonld`)
- [ ] Проверить internal links из статьи (200): L74, L85, L75, L11, L88, L86, L90, L91; CTA `/uslugi/`, `/contacts/`
- [ ] Яндекс.Вебмастер / GSC — URL отправлен (если настроено)
- [ ] Выложить `llms.txt` / `llms-full.txt` в корень сайта (артефакты в каталоге статьи и `memory/blog/lireate-site/`)

## Соцсети / каналы (из conversion-tracking-map)

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Пост: hook + ссылка + 1 факт из статьи | ☐ |
| VK / Max | Адаптировать под ЦА (дизайнеры, правообладатели, e-commerce) | ☐ |
| Email / рассылка | Если есть в conversion map | ☐ |

## Snippet для Telegram (черновик)

```
В иске недостаточно скринов нарушения: отдельно доказывают авторство и исключительное право по п. 109–110 ППВС № 10.

• Исходники и цепочка договоров важнее депонирования
• Штатный макет vs фриланс — разные маршруты (L90, L91)
• Пакет «авторство» и «нарушение» — в разных приложениях

Читать: {LIREATE_PUBLIC_SITE_URL}/kak_dokazat_avtorstvo_i_isklyuchitelnoe_pravo_v_sude/
```

## Перелинковка

- [ ] Кластер A37: ручные cross-links L89 ↔ L90 ↔ L91 (доказательства / служебность / аудит договора)
- [ ] Рассмотреть inbound из L86, L88 на anchor «доказательства авторства» (interlinker inbound — **0**)
- [ ] После publish — перезапустить `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL`

## Метрики (7 дней)

- [ ] Metrika / GA4 — goal `blog_read` или из conversion map
- [ ] Позиция primary query «как доказать авторство в суде» (ручная проверка / Wordstat)

## Notes

Indexer (2026-11-30): `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL` (--article-dir в CLI не поддерживается) — **8** автоматических вставок по репо, **0** с участием L89; ручные outbound L89→L90, L89→L91 (кластер A37). `memory/blog/interlink-suggestions.json` обновлён (96 статей). llms: `memory/blog/llms.txt` + `llms-full.txt` (96 статей); `lireate_llms_site_generate.py` → **91** записей в `memory/blog/lireate-site/llms.txt` (добавлены L89–L91); копия `llms.txt` в каталоге L89. `blog-topics.md`: L89 **status: written**. Live publish: **не выполнялся** (CRON REG.RU после merge).