# Promotion checklist — L95 kartochku-zablokirovali-po-zhalobe-pravoobladatelya-chto-podgotovit

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/kartochku_zablokirovali_po_zhalobe_pravoobladatelya_chto_podgotovit/` (подтвердить после INSERT на хостинге)  
Рубрика: Товарный знак (`category_id=9`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=9`

## Сразу после выкладки на Lireate /news

- [ ] Открыть live URL — title, excerpt, featured image, FAQ
- [ ] View source — JSON-LD BlogPosting + FAQPage (`schema.jsonld`)
- [ ] Проверить internal links (200): L75, L79, L84, L27, L96, L97 (кластер A54–A57); CTA `/uslugi/`, `/contacts/`
- [ ] Яндекс.Вебмастер / GSC — URL отправлен (если настроено)
- [ ] Сверить `memory/blog/llms.txt` и при необходимости `memory/blog/lireate-site/llms.txt`

## Соцсети / каналы

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Блокировка WB/Ozon: 10 дней, 289-ФЗ, не смешивать с претензией L75 | ☐ |
| VK / Max | Селлеры МП, жалоба правообладателя | ☐ |

## Snippet для Telegram (черновик)

```
Карточку скрыли по жалобе — не правьте текст вслепую. Зафиксируйте ЛК, объект спора и пакет под ветку (1487, знак, фото).

• Срок ответа площадке (WB ~10 дней) ≠ суд
• 289-ФЗ и КС 39-П — отдельно от письма по ст. 1252
• Спор о бренде в полях — см. L96; контрафакт от опта — L97

Читать: {LIREATE_PUBLIC_SITE_URL}/kartochku_zablokirovali_po_zhalobe_pravoobladatelya_chto_podgotovit/
```

## Перелинковка

- [ ] Кластер A54: L95 ↔ L96 ↔ L97 (indexer, 2026-12-02)
- [ ] После live — `excalibur_blog_interlinker.py --apply` (ожидаемо 0 до появления фраз-ключей в корпусе)

## Метрики (7 дней)

- [ ] Primary query «как оспорить блокировку карточки по жалобе правообладателя»

## Notes

Indexer (2026-12-02): interlinker автоматически — **0**; ручные cross-links L95→L96, L95→L97. Live-выкладка на хостинг не выполнялась (skip).