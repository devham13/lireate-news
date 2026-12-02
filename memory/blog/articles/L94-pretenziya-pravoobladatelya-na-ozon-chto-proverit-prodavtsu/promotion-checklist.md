# Promotion checklist — L94 pretenziya-pravoobladatelya-na-ozon-chto-proverit-prodavtsu

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/pretenziya_pravoobladatelya_na_ozon_chto_proverit_prodavtsu/` (подтвердить после INSERT на хостинге)  
Рубрика: Бизнес (`category_id=15`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=15`

Excalibur создаёт этот файл после `✅ ARTICLE OK` (до или после выкладки на Lireate /news).

## Сразу после [REDACTED]

- [ ] Открыть live URL — title, excerpt, featured image, FAQ
- [ ] View source — JSON-LD BlogPosting + FAQPage (`schema.jsonld`)
- [ ] Проверить internal links из статьи (200): L75, L79, L86, L93, L92, L84, L76
- [ ] Яндекс.Вебмастер / GSC — URL отправлен (если настроено)
- [ ] Выложить `llms.txt` / `llms-full.txt` в корень сайта (артефакты в каталоге статьи и `memory/blog/lireate-site/`)

## Соцсети / каналы (из conversion-tracking-map)

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Пост: hook + ссылка + 1 факт из статьи | ☐ |
| VK / Max | Адаптировать под ЦА (селлеры Ozon) | ☐ |
| Email / рассылка | Если есть в conversion map | ☐ |

## Snippet для Telegram (черновик)

```
Претензия на Ozon: уведомление в Seller и письмо правообладателя — два согласованных ответа; ориентиры 7 / 24 / 48 и жалоба продавца по ст. 14 ФЗ 289.

• Товар и контент — разные пакеты документов
• Накладная не закрывает спор о фото в слайде
• На WB — маршрут L93, не копировать таймеры

Читать: {LIREATE_PUBLIC_SITE_URL}/pretenziya_pravoobladatelya_na_ozon_chto_proverit_prodavtsu/
```

## Перелинковка

- [ ] Кластер A51: L94 ↔ L93 (сравнение площадок)
- [ ] Компенсация за фото: L92 + L76 в FAQ «платить ли сразу»
- [ ] После [REDACTED] — перезапустить `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL`

## Метрики (7 дней)

- [ ] Metrika / GA4 — goal `blog_read` или из conversion map
- [ ] Позиция primary query «претензия правообладателя ozon» (ручная проверка / Wordstat)

## Notes

Indexer (2026-12-02): interlinker `--apply` — **0** авто; ручные cross-links L94→L93 (writer+indexer), L94→L92 (footer + FAQ). llms: `memory/blog/llms.txt` + `lireate-site/llms.txt` (**94** записей); `lireate-site/llms-full.txt` — блок L94; копии llms в каталоге L94. Live [REDACTED]: **не выполнялся**.