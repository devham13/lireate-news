# QA: L231 pererabotka-proizvedeniya-spor

date: 2026-12-31
score_total: 86/100
core_eeat_lite: 19/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H1 карточки; primary_query в первом абзаце и H2; 12 H2 + FAQ 7; seo_title 50; description 144 |
| GEO / citability | 25 | 22 | ст. 1259, 1260, 1270, 1229, 1235, 1252, 1301; Пленум ВС № 10 п. 87–89, 95; саммари ВС 29.05.2024 |
| CORE-EEAT lite | 15 | 14 | 19/20 (см. ниже) |
| Human voice | 15 | 13 | slop WARNING: 0 клише; 11 длинных фраз; юридический тон без штампов |
| Fact safety | 15 | 12 | fact-check WARNING к чужому fact-bank; ручная сверка с research-notes и текстом норм |
| Contract HTML | 10 | 7 | linter PASS; нет h1/title; ссылки услуг и блога HTTP 200 |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, utility gate PASS, link-verify PASS.

## Скрипты (2026-12-31)

Повторный прогон после FIX ссылок.

- `excalibur_blog_fact_checker.py` — WARNING, exit 0 (21 факт, 3 совпали с `memory/brief/fact-bank.md` другого проекта; номера статей ГК и суммы 10 000 / 10 000 000 сверены вручную)
- `excalibur_blog_link_verify.py --site-base PUBLIC_SITE` — pass, 19 ссылок, failed_count 0
- `lireate_privacy_link_policy.py --all-lireate` — pass, violation_count 0
- `excalibur_blog_html_linter.py` — PASS
- `excalibur_blog_slop_detector.py` — WARNING, exit 0 (0 клише; 11 фраз >25 слов; Flesch 32.6)
- `excalibur_blog_cannibalization_guard.py` — WARNING, exit 0. Флаг `--article-dir` скрипт не принимает; запуск: `--blog-dir memory/blog/articles`. Пересечений L231 с другими primary_query нет
- `excalibur_blog_utility_gate.py --article-dir … --output utility-gate-report.json` — PASS (warn: meta_ab без «автора/проверить»; char_count 31797 вне устаревшей вилки 8500–9500)
- `lireate_blog_seo_gate.py` — `{"ok": true}`

Первый прогон `link_verify` — fail: SSL EOF на consultant.ru и HTTP 403 на base.garant.ru. Страницы consultant.ru при этом открываются через WebFetch; curl/urllib в этой среде рвут TLS. Зеркало gkodeksrf.ru для ст. 1301 показывает устаревший потолок 5 000 000 ₽ — его не использовали.

## ARTICLE_GUIDE

- объём: 3280 слов (норма 2500–3500)
- в `article.html` нет `<h1>` и `<title>`
- служебные коды: L231 только в `topic_id` meta; в тексте, seo_title, description, FAQ нет L231/Lxx/«кластер»
- H1 meta = карточка: «Переработали чужое произведение: какие права проверять»
- seo_url = карточка: `pererabotali_chuzhoe_proizvedenie_kakie_prava_proveryat`
- фокус: переработка / производное произведение / исключительное право; личные неимущественные права не раскрываются
- компенсация: 10 000–10 000 000 ₽ (ст. 1301, ред. с 04.01.2026); потолка 5 000 000 нет
- FAQ: 7 вопросов в «Частые вопросы»
- H2 без FAQ: 12; таблица есть; учебный пример помечен как учебный
- внутренние ссылки: услуги `/zashchita_avtorskih_prav/`, `/dogovory/`, `/yurist_po_intellektualnoy_sobstvennosti/`, `/registraciya_programm_evm/`; блог — перевод книги, срок права, экспертиза

## CORE-EEAT lite: 19/20

| ID | | Комментарий |
|----|--|-------------|
| C01 | ✓ | H1 карточки отражает тему; primary_query в первом абзаце, H2 и description |
| C02 | ✓ | первый абзац сразу отвечает, без «в этой статье» |
| C03 | ✓ | автор, издатель, студия, компания с претензией |
| C04 | ✓ | переработка, производное произведение, исключительное право объяснены |
| O01 | ✓ | H2 близки к плану research-notes |
| O02 | ✓ | от фиксации объекта к договору, претензии и шагам |
| O03 | ✓ | FAQ 7, формулировки вторичных запросов |
| O04 | ✓ | нумерованный порядок проверки |
| R01 | ✓ | блок «Коротко», FAQ, шаги |
| R02 | ✓ | нормы с URL; research-notes |
| R03 | ✓ | нет выдуманных процентов; компенсация по действующей ст. 1301 |
| R04 | ✓ | FAQ начинается с прямого ответа |
| E01 | ✓ | двусторонняя проверка прав при переработке любого произведения, не только перевод книги |
| E02 | ✓ | в секциях есть «Сделайте / Не делайте / Проверьте» |
| E03 | ✓ | CTA на услуги без переспама бренда |
| Exp01 | ✓ | режим B; пример назван учебным |
| Exp02 | ✓ | тон how-to для предпринимателя |
| Exp03 | ✓ | клише blocklist: 0 |
| Ept01 | ✓ | риск публикации без лицензии, претензия, экспертиза |
| Ept02 | ☐ | ссылок больше ориентира 2–3: 4 услуги + 3 статьи; по ARTICLE_GUIDE это норма 2–4 и 2–3 |

Veto R03 / Exp01 / slop≥2 нет.

## FIX цикл QA

- consultant.ru (SSL EOF у link_verify) → актуальные тексты ГК на rulaws.ru: ст. 1229, 1235, 1252, 1259, 1260, 1270, 1274, 1281, 1282, 1286, 1301
- base.garant.ru/72230696/ (403) → постановление Пленума ВС РФ № 10 на rulaws.ru
- текст статьи, meta, FAQ и цифры не переписывались
- cover/schema не запускались
