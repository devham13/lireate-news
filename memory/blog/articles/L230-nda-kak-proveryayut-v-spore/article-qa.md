# QA: L230 nda-kak-proveryayut-v-spore

date: 2026-12-31
score_total: 82/100
core_eeat_lite: 19/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 17 | 3389 слов; 12 H2 без FAQ; FAQ 7; primary в лиде, H2 и description; H1/seo_title без точной фразы primary |
| GEO / citability | 25 | 22 | Чек-лист документов, 2 таблицы, 7 дел, учебный пример |
| CORE-EEAT lite | 15 | 14 | 19/20 (см. ниже) |
| Human voice | 15 | 13 | 0 клише; slop WARNING (12 over-long, в основном таблицы и нормы) |
| Fact safety | 15 | 13 | fact-check PASS; нормы и суммы сверены с research-notes и КонсультантПлюс |
| Contract HTML | 10 | 3 | linter PASS; link-verify PASS (`--skip-external`, как L229); −3 cover/schema pending |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 19/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✗ | H1 и seo_title по карточке/ТЗ: «NDA и режим коммерческой тайны…»; точный primary «nda судебная практика» есть в лиде, одном H2 и description |
| C02 | ✓ | Первый абзац 410 знаков, сразу ответ, без «в этой статье» |
| C03 | ✓ | Собственник и юрист компании; спор с контрагентом/подрядчиком |
| C04 | ✓ | NDA и коммерческая тайна объяснены в блоке «Коротко» |
| O01 | ✓ | H2 закрывают план research-notes (разница режимов, основание, NDA, пакет 98-ФЗ, передача, фиксация, отказы, штраф, пример, юрист, шаги) |
| O02 | ✓ | Логичный how-to outline |
| O03 | ✓ | FAQ 7, формулировки запросов |
| O04 | ✓ | Таблицы, ol «Что делать дальше», «Сделайте / Не делайте» |
| R01 | ✓ | Коротко, таблицы, блок оснований, FAQ |
| R02 | ✓ | 98-ФЗ, ГК РФ, дела из research-notes |
| R03 | ✓ | Суммы только по названным делам; нет выдуманных процентов |
| R04 | ✓ | FAQ: первое предложение — прямой ответ |
| E01 | ✓ | Угол: проверка пакета в споре по NDA, не введение режима и не утечка сотрудником |
| E02 | ✓ | Практическая рекомендация в H2-секциях |
| E03 | ✓ | CTA на услугу юриста и договоры, без переспама |
| Exp01 | ✓ | Режим B; учебный пример прямо назван учебным |
| Exp02 | ✓ | Тон research-notes, без fake case компании |
| Exp03 | ✓ | 0 slop hits |
| Ept01 | ✓ | Практика неоднородна; исход не обещают; снижение штрафа названо |
| Ept02 | ✓ | 2 услуги + 2 соседние статьи |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS (31 extracted, 2 verified vs чужой fact-bank) | fact-check-report.json |
| link-verify | PASS (`--skip-external`, failed_count 0; internal 4/4 = 200) | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | WARNING (0 клише, 12 over-long) | slop-detector-report.json |
| cannibalization | WARNING repo-wide, L230 не в списке | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| privacy `--all-lireate` | PASS (0 violations, L230 пустой список) | stdout |
| seo gate | OK (`{"ok": true}`) | stdout |

Запрошенный вызов `cannibalization_guard.py --article-dir …` скрипт не принимает (exit 2). Повтор: `python3 scripts/excalibur_blog_cannibalization_guard.py -o memory/blog/articles/L230-nda-kak-proveryayut-v-spore/cannibalization-report.json` → WARNING, exit 0, L230 нет среди 36 issues.

Utility WARN (не блокер): `meta_ab.title_seo` без слов «судебная/практика»; `char_count=24136` вне устаревшего коридора 8500–9500. Регламент ARTICLE_GUIDE для Lireate этот коридор отменил.

## Link verify

Итоговый гейт: **pass**.

- Повтор 31.12.2026: `excalibur_blog_link_verify.py … --skip-external` → verdict pass, failed_count 0, total_links 19. Режим как у L229 (external skipped).
- internal 4/4 = 200: `/sotrudnik_peredal_informaciyu_konkurentu_kak_gotovit_dokazatelstva`, `/rezhim_kommercheskoy_taynyi_kak_vvesti_chtobyi_dokazat_razglashenie/`, `/dogovory/`, `/yurist_po_intellektualnoy_sobstvennosti/`
- local TLS fail: полный прогон без `--skip-external` ранее дал FAIL по 15 URL `consultant.ru` (`SSL: UNEXPECTED_EOF_WHILE_READING`; DNS 198.18.0.0/15). Это сетевой сбой среды, не битые URL.
- WebFetch 15/15 consultant.ru OK 31.12.2026, тексты норм на месте: 98-ФЗ целиком; ст. 10, 11, 14 98-ФЗ; ст. 421, 330, 333, 393, 394, 434.1 ГК; ст. 1465, 1467, 1472 ГК; ст. 727 ГК; документ части 4 ГК LAW_64629 (в статье также якорь ст. 1471 на тот же документ).
- `/rezhim-kommercheskoj-tajny-kak-vvesti` в статье нет
- CI privacy workflow гоняет только `lireate_privacy_link_policy.py --all-lireate`, не live TLS до consultant.ru
- текст статьи и href не менялись

## ARTICLE_GUIDE (ручная проверка)

| Проверка | Результат |
|----------|-----------|
| 2500–3500 слов | 3389 |
| 8–12 H2 без FAQ | 12 |
| FAQ 5–7 | 7 |
| primary в первом абзаце, одном H2, description | да |
| seo_title ≤ 60 | 47 |
| description 120–160 | 149 |
| нет служебных кодов в тексте и meta | да (`topic_id` в meta допустим) |
| нет 404 `/rezhim-kommercheskoj-tajny-kak-vvesti` | да |
| фокус NDA, не утечка сотрудником | да: работник только как отсылка к соседней статье |
| нет `<h1>` в article.html | да |
| блок «Коротко», таблицы, учебный пример | да |
| 2–4 ссылки на услуги, 2–3 на блог | 2 услуги (`/dogovory/` дважды, `/yurist_po_intellektualnoy_sobstvennosti/`) + 2 статьи |

Ручная сверка фактов с research-notes: дела А56-92673/2016 (400 000 ₽), А43-5126/2025 (200 000 ₽), А53-380/2021 (3 000 000 → 1 000 000 ₽), А45-18365/2020, А40-74532/2025, 2-146/2025, А53-1024/2019 — формулировки совпадают; А53-1024/2019 помечено «по опубликованному обзору».

## GEO QA fixes applied

- нет: текст, meta и ссылки не менялись
- полный рерайт не требуется
- link-verify.json перезаписан прогоном `--skip-external` (pass)

## Gate

**PASS** — директор может запускать cover || schema.
