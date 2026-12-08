# Promotion checklist — L118 skrinshoty-v-intellektualnom-spore-kak-otsenit-dokazatelstva

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/skrinshoty_v_intellektualnom_spore_kak_otsenit_dokazatelstva/` (подтвердить после INSERT)  
Рубрика: Бизнес (`category_id=15`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=15`  
Кластер: A96 ↔ L117 (фиксация в сети), L85 (авторство фото), L74 (иск), L27 (МП), L89 (право на иск в суде)

## Сразу после выкладки

- [ ] Live URL, cover collage-v1, inline collages, FAQ, `schema.jsonld`
- [ ] Internal links: L117, L74, L85, L27; п. 55 / п. 109 ППВС № 10, ст. 64/67 ГПК
- [ ] GSC / Вебмастер

## Соцсети / каналы

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Матрица фактов: скрин ≠ право на иск; нотариус не обязателен (С01-1306/2022) | ☐ |
| Max / соцсети | Отстройка от L117 — оценка папки, не съёмка | ☐ |

## Snippet для Telegram (черновик)

```
Скриншоты уже в папке, но суд примет? Сначала матрица: что доказывает каждый файл.

• п. 55 ППВС: URL + время; нотариус — опция, не догма
• авторство и право на иск — L85 / иные материалы
• доснять реквизиты → L117; иск → L74

Читать: {LIREATE_PUBLIC_SITE_URL}/skrinshoty_v_intellektualnom_spore_kak_otsenit_dokazatelstva/
```

## Перелинковка

- [ ] L118↔L117/L74/L85/L27 — writer; interlinker авто в/из L118 — **0** (outbound ручные в `article.html`)
- [ ] После live — перезапустить `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL`

## Метрики (7 дней)

- [ ] Primary query «скриншоты как доказательство авторских прав»

## Notes

Indexer (2026-12-08): `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL` (--article-dir в CLI не поддерживается) — **0** авто в L118; глобально **9** opportunities, правки в L08 (×2), L20 (×2), L24, L107, L114, L119, L120. `memory/blog/llms.txt` + `llms-full.txt` (124); `lireate_llms_site_generate.py` → **119** в `memory/blog/lireate-site/llms.txt`; в `lireate-site/llms-full.txt` — блок L118; копия `llms.txt` в каталоге. Журнал live-постов в `shared/` не обновлялся. CRON INSERT не выполнялся.