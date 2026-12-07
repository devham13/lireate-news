# Promotion checklist — L115 spor-zakazchika-i-razrabotchika-komu-prinadlezhit-prava-na-kod

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/spor_zakazchika_i_razrabotchika_komu_prinadlezhit_prava_na_kod/` (подтвердить после INSERT)  
Рубрика: Программа ЭВМ (`category_id=19`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=19`  
Кластер: A87 ↔ L32 (плагиат ПО), L74 (иск), L35/L42 (автор/штат), L102 (реестр ПО)

## Сразу после выкладки

- [ ] Live URL, cover collage-v1, inline collages, FAQ, `schema.jsonld`
- [ ] Internal links: L32, L74, L35, L42, L102, `/registraciya_programm_evm/`; ст. 1288 / 1295 / 1296
- [ ] GSC / Вебмастер

## Соцсети / каналы

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Оплата ≠ отчуждение: таблица договор → git → акт | ☐ |
| Max / соцсети | Фрилансер vs студия vs штат — без обещания исхода | ☐ |

## Snippet для Telegram (черновик)

```
Разработчик не отдал репозиторий после оплаты? Права зависят от автора и формулировок договора.

• ст. 1288 (фриланс), 1296 (подряд), 1295 (штат)
• акт приёмки не заменяет отчуждение у физлица
• git + платежи + ТЗ в одной папке

Читать: {LIREATE_PUBLIC_SITE_URL}/spor_zakazchika_i_razrabotchika_komu_prinadlezhit_prava_na_kod/
```

## Перелинковка

- [ ] L115↔L32/L74 — writer; interlinker авто в L115 — **0**

## Метрики (7 дней)

- [ ] Primary query «как определить кому принадлежат права на код спор»

## Notes

Indexer (2026-12-07): `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL` (--article-dir в CLI не поддерживается) — **0** авто в L115; глобально **4** вставки (L20→L102, L114→L06, L107→L06, L24→L114). `memory/blog/llms.txt` + `llms-full.txt` (121); `lireate_llms_site_generate.py` → **116** в `memory/blog/lireate-site/llms.txt`; в `lireate-site/llms-full.txt` — блок L115; копия `llms.txt` в каталоге. Журнал live-постов в `shared/` не обновлялся. CRON INSERT не выполнялся.