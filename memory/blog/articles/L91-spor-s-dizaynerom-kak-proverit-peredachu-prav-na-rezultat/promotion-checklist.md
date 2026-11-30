# Promotion checklist — L91 spor-s-dizaynerom-kak-proverit-peredachu-prav-na-rezultat

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/spor_s_dizaynerom_kak_proverit_peredachu_prav_na_rezultat/` (подтвердить после INSERT на хостинге)  
Рубрика: Авторское право (`category_id=8`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=8`

Excalibur создаёт этот файл после `✅ ARTICLE OK` (до или после выкладки на Lireate /news).

## Сразу после publish

- [ ] Открыть live URL — title, excerpt, featured image, FAQ
- [ ] View source — JSON-LD BlogPosting + FAQPage (`schema.jsonld`)
- [ ] Проверить internal links из статьи (200): L11, L88, L87, L74, L89, L90, L35 (interlinker); CTA `/uslugi/`, `/contacts/`
- [ ] Яндекс.Вебмастер / GSC — URL отправлен (если настроено)
- [ ] Выложить `llms.txt` / `llms-full.txt` в корень сайта (артефакты в каталоге статьи и `memory/blog/lireate-site/`)

## Соцсети / каналы (из conversion-tracking-map)

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Пост: hook + ссылка + 1 факт из статьи | ☐ |
| VK / Max | Адаптировать под ЦА (маркетинг, e-commerce, стартапы) | ☐ |
| Email / рассылка | Если есть в conversion map | ☐ |

## Snippet для Telegram (черновик)

```
Оплатили макет — а PNG не равен исключительному праву. Без письменного отчуждения (ст. 1234) или лицензии риск по ст. 1301.

• Аудит: договор → акт → назначение платежа → исходники
• Штатный дизайнер — маршрут L90, не путать с фрилансом
• Мало документов — пакет доказательств L89

Читать: {LIREATE_PUBLIC_SITE_URL}/spor_s_dizaynerom_kak_proverit_peredachu_prav_na_rezultat/
```

## Перелинковка

- [ ] Кластер A40: cross-links L91 ↔ L89 ↔ L90 (TL;DR + footer)
- [ ] Interlinker outbound L91→L35 по «договор авторского заказа» (slug `/avtorskoe-voznagrazhdenie-po-gk-rf/` — сверить live ЧПУ)
- [ ] После publish — перезапустить `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL`

## Метрики (7 дней)

- [ ] Metrika / GA4 — goal `blog_read` или из conversion map
- [ ] Позиция primary query «спор с дизайнером об авторских правах» (ручная проверка / Wordstat)

## Notes

Indexer (2026-11-30): interlinker — **1** outbound L91→L35 («договор авторского заказа»); ручные cross-links L91→L89, L90 в TL;DR (writer). llms: `memory/blog/llms.txt` + `lireate-site/` (**91** записей); копия `llms.txt` в каталоге L91. Live publish: **не выполнялся**.