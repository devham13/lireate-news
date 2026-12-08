# Promotion checklist — L119 mirovoe-soglashenie-po-sporu-o-pravah-kakie-usloviya-obsudit

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/mirovoe_soglashenie_po_sporu_o_pravakh_kakie_usloviya_obsudit/` (подтвердить после INSERT)  
Рубрика: Бизнес (`category_id=15`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=15`  
Кластер: A100 ↔ L74 (защита в суде), L92 (расчёт компенсации), L116 (подсудность), L76 (снижение компенсации)

## Сразу после выкладки

- [ ] Live URL, cover collage-v1, inline collages, FAQ, `schema.jsonld`
- [ ] Internal links: L74, L92, L116, L06 (классы МКТУ); ст. 140–142 АПК, ст. 1301 / п. 4 ст. 1515
- [ ] GSC / Вебмастер

## Соцсети / каналы

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Не «суд перепишет мировое»: утверждение ст. 141 АПК без подмены текста | ☐ |
| Max / соцсети | Объекты + сумма + снятие контента в одном файле до подписания | ☐ |

## Snippet для Telegram (черновик)

```
Иск в суде, а стороны хотят закрыть дело без решения? Мировое по ИС — это договор, не улыбка.

• объекты: ТЗ, патент, произведение, URL
• выплаты и сроки снятия материалов
• полномочия и утверждение ст. 141 АПК

Читать: {LIREATE_PUBLIC_SITE_URL}/mirovoe_soglashenie_po_sporu_o_pravakh_kakie_usloviya_obsudit/
```

## Перелинковка

- [ ] L119↔L74/L92/L116 — writer; indexer **1** авто outbound L119→L06 (`классы МКТУ`)

## Метрики (7 дней)

- [ ] Primary query «мировое соглашение по интеллектуальным правам»

## Notes

Indexer (2026-12-08): `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL` (--article-dir в CLI не поддерживается) — **1** авто в L119 (→ L06); глобально **9** opportunities, правки в 7 `article.html` (L08, L20, L24, L107, L114, L119, L120). `memory/blog/llms.txt` + `llms-full.txt` (124); `lireate_llms_site_generate.py` → **119** в `memory/blog/lireate-site/llms.txt`; в `lireate-site/llms-full.txt` — блок L119; копия `llms.txt` в каталоге. Журнал live-постов в `shared/` не обновлялся. CRON INSERT не выполнялся.