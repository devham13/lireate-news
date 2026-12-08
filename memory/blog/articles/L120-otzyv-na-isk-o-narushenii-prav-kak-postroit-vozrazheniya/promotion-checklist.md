# Promotion checklist — L120 otzyv-na-isk-o-narushenii-prav-kak-postroit-vozrazheniya

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/otzyv_na_isk_o_narushenii_prav_kak_postroit_vozrazheniya/` (подтвердить после INSERT на хостинге)  
Рубрика: Бизнес (`category_id=15`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=15`  
Кластер: A101 ↔ L74 (досудебка и иск), L92 (расчёт компенсации), L116 (подсудность), L06 (МКТУ в отзыве по ТЗ)

## Сразу после выкладки

- [ ] Live URL, cover collage-v1, inline collages, FAQ, `schema.jsonld`
- [ ] Internal links: L74, L92, L116 (writer); L06 (interlinker «классы МКТУ»); ст. 131 АПК / ст. 149–150 ГПК
- [ ] GSC / Вебмастер

## Соцсети / каналы

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Шаблон из поиска ≠ отзыв: таблица «довод истца → ваш ответ → приложение» | ☐ |
| Max / соцсети | Арбитраж отзыв vs ГПК возражения; не путать со ст. 131 ГПК | ☐ |

## Snippet для Telegram (черновик)

```
Иск за фото, знак или текст? Отзыв без ответа на каждый довод суд читает как слабую позицию.

• ст. 131 АПК (отзыв) vs ст. 149 ГПК (возражения)
• п. 55 ППВС № 10 и оспаривание п. 1.1 ст. 1252
• расчёт сравнить с L92, досудебка — L74

Читать: {LIREATE_PUBLIC_SITE_URL}/otzyv_na_isk_o_narushenii_prav_kak_postroit_vozrazheniya/
```

## Перелинковка

- [ ] Кластер A101: L120 ↔ L74 ↔ L92 ↔ L116 (writer)
- [ ] Interlinker: **L120→L06** по «классы МКТУ» (1 авто в L120)

## Метрики (7 дней)

- [ ] Primary query «отзыв на иск о нарушении исключительных прав»

## Notes

Indexer (2026-12-08): `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL` (--article-dir в CLI не поддерживается) — **1** автоматическая вставка **L120→L06**; глобально **8** вставок (L20→L102, L20→L64, L114→L06, L119→L06, L107→L06, L08→L21, L08→L53, L24→L114). `memory/blog/llms.txt` + `llms-full.txt` (124); `lireate_llms_site_generate.py` → **119** в `memory/blog/lireate-site/llms.txt`; в `lireate-site/llms-full.txt` — блок L120; копия `llms.txt` в каталоге. CRON INSERT не выполнялся.