# Promotion checklist — L130 kak-dokazat-ispolzovanie-tovarnogo-znaka-v-spore

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/kak_dokazat_ispolzovanie_tovarnogo_znaka_v_spore/` (подтвердить после INSERT на хостинге)  
Рубрика: Товарный знак (`category_id=9`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=9`  
Кластер: A20 ↔ досрочное прекращение (ст. 1486), спор о нарушении, претензия за использование

## Сразу после выкладки

- [ ] Live URL, cover collage-v1, inline collages, FAQ, `schema.jsonld`
- [ ] Internal links writer: досрочное прекращение, нарушение ТЗ, претензия, изменение знака, сходство
- [ ] GSC / Вебмастер

## Соцсети / каналы

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Трёхлетие до письма истца + цепочка УПД/оплата/знак на товаре | ☐ |
| Max / соцсети | Правообладатель vs истец по ст. 1486; реклама не вместо оборота | ☐ |

## Snippet для Telegram (черновик)

```
Спор о неиспользовании ТЗ? Суд смотрит позицию перечня, оборот за три года до предложения истца и знак на товаре.

• п. 3 ст. 1486 — бремя на правообладателе
• договор → УПД → оплата → этикетка
• реклама только в связке со сделкой

Читать: {LIREATE_PUBLIC_SITE_URL}/kak_dokazat_ispolzovanie_tovarnogo_znaka_v_spore/
```

## Перелинковка

- [ ] Кластер A20: L130 ↔ иск о неиспользовании ↔ ответ на претензию
- [ ] Interlinker (2026-12-11): автоматических вставок в L130 — **0**; чужие `article.html` после прогона откатаны с `main`

## Метрики (7 дней)

- [ ] Primary query «как доказать использование товарного знака»

## Notes

Indexer (2026-12-11): `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL`; `memory/blog/llms.txt` — три строки L130–L132 (title/description AEO, URL с подчёркиваниями). INSERT на хостинге не выполнялся.