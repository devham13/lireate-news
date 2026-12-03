# Promotion checklist — L111 osparivanie-patenta-osnovaniya-poryadok-i-dokumenty

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/osparivanie_patenta_osnovaniya_poryadok_i_dokumentyi/` (подтвердить после INSERT)  
Рубрика: Патент (`category_id=20`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=20`  
Кластер: оспаривание выданного патента ↔ L43 (до выдачи), L04, L109, L110

## Сразу после выкладки

- [ ] Live URL, cover, FAQ, `schema.jsonld`
- [ ] Internal links: L43, L04, L100, L109, L110; ППС ст. 1398, пошлина 1.27.3, СИП
- [ ] GSC / Вебмастер

## Соцсети / каналы

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | ППС vs СИП: уровень техники до приоритета | ☐ |
| ВКонтакте / Max | Отмена патента конкурента — документы | ☐ |

## Snippet для Telegram (черновик)

```
Патент конкурента закрывает рынок? Возражение в ППС по ст. 1398 — не путать с претензией о деньгах.

• Основания пп. 1–4 ст. 1398
• Пошлина 1.27.3 (сверка таблицы Роспатента)
• Параллельно — чек-лист ответчика L110

Читать: {LIREATE_PUBLIC_SITE_URL}/osparivanie_patenta_osnovaniya_poryadok_i_dokumentyi/
```

## Перелинковка

- [ ] L111↔L110, L111→L109 (writer); отличие от L43 в таблице и intro
- [ ] Interlinker авто в L111 — **0**

## Метрики (7 дней)

- [ ] Primary query «как оспорить патент»

## Notes

Indexer (2026-12-03): interlinker `--apply` — **0** авто в L111; кластер L109–L111 — ручные ссылки writer. llms: блок в `lireate-site/llms-full.txt`, копия `llms.txt` в каталоге. CRON INSERT; файл очереди на хостинге **не** менялся.