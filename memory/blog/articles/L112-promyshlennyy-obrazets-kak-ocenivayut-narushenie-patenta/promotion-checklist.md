# Promotion checklist — L112 promyshlennyy-obrazets-kak-ocenivayut-narushenie-patenta

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/promyshlennyy_obrazets_kak_ocenivayut_narushenie_patenta/` (подтвердить после INSERT)  
Рубрика: Патент (`category_id=20`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=20`  
Кластер: нарушение промобразца ↔ L109 (изобретение), L110 (претензия), L111 (оспаривание), L26 (регистрация дизайна)

## Сразу после выкладки

- [ ] Live URL, cover collage-v1, FAQ, `schema.jsonld`
- [ ] Internal links: L109, L110, L111, L26, рубрика Патент; п. 3 ст. 1358, ст. 1406.1
- [ ] GSC / Вебмастер

## Соцсети / каналы

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Два теста ст. 1358 + таблица без вердикта | ☐ |
| Max / соцсети | Похожий корпус у конкурента — промобразец | ☐ |

## Snippet для Telegram (черновик)

```
Похожий силуэт у конкурента? Спор о промобразце — не claim chart изобретения.

• существенные признаки vs общее впечатление (п. 3 ст. 1358)
• таблица по изображениям патента без вывода «нарушение»
• претензия и оборот — L110

Читать: {LIREATE_PUBLIC_SITE_URL}/promyshlennyy_obrazets_kak_ocenivayut_narushenie_patenta/
```

## Перелинковка

- [ ] L112↔L109/L110/L111 — writer; interlinker авто в L112 — **0**
- [ ] После live — перезапустить `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL`

## Метрики (7 дней)

- [ ] Primary query «спор о нарушении промышленного образца»

## Notes

Indexer (2026-12-04): `excalibur_blog_interlinker.py --apply` (118 статей) — **0** авто в L112; глобально **4** вставки (L114→L06, L107→L06, L20→L102, L24→L114). `memory/blog/llms.txt` + `llms-full.txt` (118); `lireate_llms_site_generate.py` → **113** в `memory/blog/lireate-site/llms.txt`; в `lireate-site/llms-full.txt` — блок L112. Копия `llms.txt` в каталоге. CRON INSERT не выполнялся.