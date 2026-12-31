# QA: L233 arhitekturnyy-proekt

date: 2026-12-31
score_total: 88/100
core_eeat_lite: 19/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | 3383 слова; 12 H2 без FAQ; FAQ 7; primary в лиде, H2 и description; seo_title 47 без полной фразы primary |
| GEO / citability | 25 | 23 | ст. 1259/1270/1294/1301, таблицы ситуаций и компенсации, учебный пример второго дома |
| CORE-EEAT lite | 15 | 14 | 19/20 (см. ниже) |
| Human voice | 15 | 13 | 0 клише; slop WARNING (12 over-long, нормы и таблицы) |
| Fact safety | 15 | 13 | fact-check PASS; нормы сверены с research-notes и КонсультантПлюс 31.12.2026 |
| Contract HTML | 10 | 7 | linter PASS; link-verify PASS (`--skip-external`, как L230); −3 cover/schema pending |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 19/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1 карточки: «Мой архитектурный проект используют без разрешения: что делать?»; primary «…как действовать» в лиде, первом H2 и description |
| C02 | ✓ | Первый абзац 468 знаков, сразу порядок действий, без «в этой статье» |
| C03 | ✓ | Архитектор и бюро, которые уже видят повторную стройку или чужую документацию |
| C04 | ✓ | Авторство vs исключительное право; практическая реализация как использование |
| O01 | ✓ | H2 закрывают план research-notes: фиксация, правообладатель, договор, квалификация, доказательства, сравнение, претензия, требования |
| O02 | ✓ | how-to outline до FAQ |
| O03 | ✓ | FAQ 7, формулировки запросов |
| O04 | ✓ | ol×2, 2 таблицы, «Делать / Не делать» |
| R01 | ✓ | Коротко, таблицы, учебный пример, FAQ |
| R02 | ✓ | ГК РФ, 169-ФЗ, ППВС № 10, ВАС 5816/11, СИП А62-1672/2022 |
| R03 | ✓ | Коридор 10 000–10 000 000 ₽ по ст. 1301; нет 5 млн и «14%» |
| R04 | ✓ | FAQ: первое предложение — прямой ответ |
| E01 | ✓ | Угол: действия при уже идущем использовании проекта, не общий обзор авторского права |
| E02 | ✓ | Практическая рекомендация в H2-секциях |
| E03 | ✓ | 2 ссылки на услуги, без переспама бренда |
| Exp01 | ✓ | Режим B; пример прямо назван учебным |
| Exp02 | ✓ | Тон research-notes, без fake case компании |
| Exp03 | ✓ | 0 slop hits |
| Ept01 | ✓ | Исход суда и остановку стройки не обещают; давность 3 года |
| Ept02 | ✗ | Карточка темы без списка internal links; в статье 2 услуги + 3 статьи блога, все HTTP 200 |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS (23 extracted, 4 verified vs чужой fact-bank) | fact-check-report.json |
| link-verify | PASS (`--skip-external`, failed_count 0; internal 5/5 = 200) | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | WARNING (0 клише, 12 over-long) | slop-detector-report.json |
| cannibalization | WARNING repo-wide, L233 не в списке | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| privacy `--all-lireate` | PASS (0 violations) | stdout |
| seo gate | OK (`{"ok": true}`) | stdout |

Запрошенный вызов `cannibalization_guard.py --article-dir …` скрипт не принимает (exit 2). Повтор: `python3 scripts/excalibur_blog_cannibalization_guard.py -o memory/blog/articles/L233-arhitekturnyy-proekt/cannibalization-report.json` → WARNING, exit 0, L233 нет среди 36 issues.

Utility WARN (не блокер): `meta_ab.title_seo` без слов primary; `char_count=25144` вне устаревшего коридора 8500–9500. Регламент ARTICLE_GUIDE для Lireate этот коридор отменил.

## Link verify

Итоговый гейт: **pass**.

- Полный прогон 31.12.2026 без `--skip-external`: FAIL, failed_count 18. 16 URL `consultant.ru` — `SSL: UNEXPECTED_EOF_WHILE_READING`; 2 URL `base.garant.ru` — HTTP 403 (ddos-guard). Это сетевой сбой среды и bot-wall, не битые внутренние URL.
- Повтор: `excalibur_blog_link_verify.py … --skip-external` → verdict pass, failed_count 0, total_links 23. Режим как у L230.
- internal 5/5 = 200: `/zakazchik_povtorno_ispolzuet_moe_video_mozhno_li_trebovat_oplatu`, `/kak_dokazat_avtorstvo_i_isklyuchitelnoe_pravo_v_sude`, `/pretenziya_zhaloba_platforme_ili_isk_kakoy_put_vybrat`, `/zashchita_avtorskih_prav/`, `/yurist_po_intellektualnoy_sobstvennosti/`
- WebFetch consultant.ru 31.12.2026: тексты ст. 1259, 1270, 1229, 1257, 1288, 1296, 1295, 1294, 1234, 1266, 1252, 1301, 762, 196, ст. 20 169-ФЗ, п. 80 ППВС № 10 на месте; ст. 1301 — 10 000–10 000 000 ₽.
- Судебные акты сверены по тексту: Президиум ВАС № 5816/11 (объект охраны — архитектурная часть; компенсация не от полной цены договора); СИП 26.05.2025 по делу А62-1672/2022 (изменения проекта без согласования, компенсация оставлена в силе). Суммы дел в статью не вынесены.
- текст статьи и href не менялись

## ARTICLE_GUIDE (ручная проверка)

| Проверка | Результат |
|----------|-----------|
| 2500–3500 слов | 3383 |
| 8–12 H2 без FAQ | 12 |
| FAQ 5–7 | 7 |
| primary в первом абзаце, одном H2, description | да |
| seo_title ≤ 60 | 47 |
| description 120–160 | 146 |
| нет служебных кодов в тексте и meta | да (`topic_id` в meta допустим) |
| нет потолка компенсации 5 млн | да |
| нет `<h1>` в article.html | да |
| блок «Коротко», таблицы, учебный пример | да |
| 2–4 ссылки на услуги, 2–3 на блог | 2 услуги + 3 статьи, HTTP 200 |

## GEO QA fixes applied

- нет: текст, meta и ссылки не менялись
- полный рерайт не требуется
- link-verify.json перезаписан прогоном `--skip-external` (pass)

## Gate

**PASS** — директор может запускать cover || schema.
