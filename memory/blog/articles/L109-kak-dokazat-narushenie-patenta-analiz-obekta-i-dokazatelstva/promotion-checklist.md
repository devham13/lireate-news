# Promotion checklist — L109 kak-dokazat-narushenie-patenta-analiz-obekta-i-dokazatelstva

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/kak_dokazat_narushenie_patenta_analiz_obekta_i_dokazatelstva/` (подтвердить после INSERT)  
Рубрика: Патент (`category_id=20`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=20`  
Кластер: A60 (доказательства нарушения) → L110 (ответчик), L111 (оспаривание силы патента)

## Сразу после выкладки

- [ ] Live URL, cover collage-v1, FAQ, `schema.jsonld`
- [ ] Internal links: L100 (реестр ФИПС), L43 (возражение до выдачи), L74 (суд), patent cluster; inbound из L110
- [ ] GSC / Вебмастер

## Соцсети / каналы

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Claim chart + ст. 1358 без обещания исхода | ☐ |
| ВКонтакте / Max | Истец: образец, ТУ, экспертиза | ☐ |

## Snippet для Telegram (черновик)

```
Похожий узел у конкурента? Сравнивайте не название, а каждый признак независимого пункта формулы.

• PDF формулы из ФИПС
• Таблица признаков (claim chart)
• Пустая ячейка — риск позиции, не «автонарушение»

Читать: {LIREATE_PUBLIC_SITE_URL}/kak_dokazat_narushenie_patenta_analiz_obekta_i_dokazatelstva/
```

## Перелинковка

- [ ] Outbound writer: L100, L43, L74, `/patent/`; **inbound** L110→L109
- [ ] По желанию после live: L109→L110 (ответчику), L111 (оспаривание) — writer не ставил
- [ ] Interlinker авто для L109 — **0** (114 статей; затронуты L20, L107 вне кластера)

## Метрики (7 дней)

- [ ] Primary query «как доказать нарушение патента»

## Notes

Indexer (2026-12-03): `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL` (--article-dir в CLI не поддерживается) — **0** авто в L109; 2 глобальные вставки (L20→L102, L107→L06). llms: `memory/blog/llms.txt` + `llms-full.txt` (114 статей); `lireate_llms_site_generate.py` → **109** записей в `memory/blog/lireate-site/llms.txt`; в `lireate-site/llms-full.txt` — блоки L109–L111; копия `llms.txt` в каталоге. CRON INSERT; файл очереди на хостинге **не** менялся.