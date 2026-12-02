# Promotion checklist — L92 kompensatsiya-za-narushenie-avtorskih-prav-kak-podgotovit-raschet

Дата публикации: YYYY-MM-DD  
Live URL: `{LIREATE_PUBLIC_SITE_URL}/kompensatsiya_za_narushenie_avtorskih_prav_kak_podgotovit_raschet/` (подтвердить после INSERT на хостинге)  
Рубрика: Авторское право (`category_id=8`) — `{LIREATE_PUBLIC_SITE_URL}/news?num=2&category=8`

Excalibur создаёт этот файл после `✅ ARTICLE OK` (до или после выкладки на Lireate /news).

## Сразу после [REDACTED]

- [ ] Открыть live URL — title, excerpt, featured image, FAQ
- [ ] View source — JSON-LD BlogPosting + FAQPage (`schema.jsonld`)
- [ ] Проверить internal links из статьи (200): L85, L89, L74, L81, L76, L93, L94
- [ ] Яндекс.Вебмастер / GSC — URL отправлен (если настроено)
- [ ] Выложить `llms.txt` / `llms-full.txt` в корень сайта (артефакты в каталоге статьи и `memory/blog/lireate-site/`)

## Соцсети / каналы (из conversion-tracking-map)

| Канал | Действие | Статус |
|-------|----------|--------|
| Telegram | Пост: hook + ссылка + 1 факт из статьи | ☐ |
| VK / Max | Адаптировать под ЦА (правообладатели, фото/дизайн) | ☐ |
| Email / рассылка | Если есть в conversion map | ☐ |

## Snippet для Telegram (черновик)

```
Компенсация по ст. 1301 — не «любая цифра»: на каждый эпизод один способ из п. 1 ст. 1301 и база 2× лицензии на это произведение.

• Твёрдая сумма: потолок 5 или 10 млн с 04.01.2026
• Убытки не складываются (п. 59 ППВС № 10)
• МП: продавцу — L93/L94; истцу — таблица расчёта

Читать: {LIREATE_PUBLIC_SITE_URL}/kompensatsiya_za_narushenie_avtorskih_prav_kak_podgotovit_raschet/
```

## Перелинковка

- [ ] Кластер A46: cross-links L92 ↔ L93 ↔ L94 (маркетплейс + ст. 1301)
- [ ] Связка L85 → L92 → L74 для истца по фото
- [ ] После [REDACTED] — перезапустить `excalibur_blog_interlinker.py --apply --blog-dir memory/blog/articles --site-base $LIREATE_PUBLIC_SITE_URL`

## Метрики (7 дней)

- [ ] Metrika / GA4 — goal `blog_read` или из conversion map
- [ ] Позиция primary query «компенсация за нарушение авторских прав» (ручная проверка / Wordstat)

## Notes

Indexer (2026-12-02): interlinker `--apply` — **0** авто (99 статей; anchor_variants L92 не сматчились); ручные cross-links L92→L93, L94 (intro + footer). llms: `memory/blog/llms.txt` + `llms-full.txt` (99 статей); `lireate_llms_site_generate.py` → **94** записей в `memory/blog/lireate-site/llms.txt`; в `lireate-site/llms-full.txt` добавлены блоки L92–L94; копии llms в каталоге L92. Live [REDACTED]: **не выполнялся**.