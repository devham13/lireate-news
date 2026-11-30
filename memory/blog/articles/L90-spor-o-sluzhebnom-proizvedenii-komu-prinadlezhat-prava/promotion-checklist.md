# Promotion checklist — L90 spor-o-sluzhebnom-proizvedenii-komu-prinadlezhat-prava

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/spor_o_sluzhebnom_proizvedenii_komu_prinadlezhat_prava/` (подтвердить после INSERT на хостинге)  
Рубрика: Авторское право (`category_id=8`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=8`

Excalibur создаёт этот файл после `✅ ARTICLE OK` (до или после выкладки на Lireate /news).

## Сразу после publish

- [ ] Открыть live URL — title, excerpt, featured image, FAQ
- [ ] View source — JSON-LD BlogPosting + FAQPage (`schema.jsonld`)
- [ ] Проверить internal links из статьи (200): L42, L89, L91; CTA `/uslugi/`, `/contacts/`
- [ ] Яндекс.Вебмастер / GSC — URL отправлен (если настроено)
- [ ] Выложить `llms.txt` / `llms-full.txt` в корень сайта (артефакты в каталоге статьи и `memory/blog/lireate-site/`)

## Соцсети / каналы (из conversion-tracking-map)

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Пост: hook + ссылка + 1 факт из статьи | ☐ |
| VK / Max | Адаптировать под ЦА (HR, ИТ-директора, основатели) | ☐ |
| Email / рассылка | Если есть в conversion map | ☐ |

## Snippet для Telegram (черновик)

```
Уволившийся дизайнер требует права на макет? Служебность доказывает работодатель по п. 104 ППВС № 10 — ноутбук и зарплата не аргумент.

• 1295 vs 1296: штат и подрядчик — разные пакеты
• Три года: использование или возврат прав автору
• Исходники в суде — см. L89; фриланс — L91

Читать: {LIREATE_PUBLIC_SITE_URL}/spor_o_sluzhebnom_proizvedenii_komu_prinadlezhat_prava/
```

## Перелинковка

- [ ] Кластер A39: cross-links L90 ↔ L89 ↔ L91 (writer + indexer footer/FAQ)
- [ ] Рассмотреть inbound из L42 на anchor «служебное произведение судебный спор» (interlinker inbound — **0**)
- [ ] После publish — перезапустить `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL`

## Метрики (7 дней)

- [ ] Metrika / GA4 — goal `blog_read` или из conversion map
- [ ] Позиция primary query «служебное произведение судебный спор» (ручная проверка / Wordstat)

## Notes

Indexer (2026-11-30): interlinker — **0** автоматических вставок с участием L90; ручные outbound L90→L91 (FAQ 1295/1296), footer L90→L89, L91. llms: полная перегенерация `memory/blog/` + `lireate-site/` (**91** L-записей); копия `llms.txt` в каталоге L90. Live publish: **не выполнялся**.