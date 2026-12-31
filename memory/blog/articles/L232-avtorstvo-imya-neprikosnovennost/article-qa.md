# QA: L232 avtorstvo-imya-neprikosnovennost

date: 2026-12-31
score_total: 88/100
core_eeat_lite: 19/20
link_verify: script FAIL (TLS VM); internal 6/6 HTTP 200; 18/18 внешних URL открыты через внешний fetch
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | 3153 слова; 12 H2 без FAQ; FAQ 7; primary в лиде и первом H2; seo_title 45; description 151 |
| GEO / citability | 25 | 23 | Таблица прав, пакет фактов, претензия, отграничение от ст. 1301 и переработки |
| CORE-EEAT lite | 15 | 14 | 19/20 (см. ниже) |
| Human voice | 15 | 13 | 0 клише; slop WARNING (3 over-long, юридические формулировки) |
| Fact safety | 15 | 13 | fact-check PASS; нормы сверены с consultant.ru и research-notes |
| Contract HTML | 10 | 7 | linter PASS; обложка/inline уже вставлены параллельным шагом |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, ссылки услуг и статей открываются, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 19/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✗ | H1 карточки «Не указали автора или изменили произведение…»; точный primary есть в seo_title, лиде, первом H2 |
| C02 | ✓ | Первый абзац 409 знаков, сразу ответ, без «в этой статье» |
| C03 | ✓ | Автор произведения и представитель, который готовит претензию |
| C04 | ✓ | Авторство, имя, неприкосновенность объяснены в блоке «Коротко» |
| O01 | ✓ | H2 закрывают план research-notes |
| O02 | ✓ | Квалификация → факты → претензия → пример → юрист → шаги → FAQ |
| O03 | ✓ | FAQ 7, формулировки запросов |
| O04 | ✓ | Таблица, два ol, «Сделайте / Не делайте» |
| R01 | ✓ | Коротко, таблица прав, учебный пример, FAQ |
| R02 | ✓ | ГК РФ, ППВС № 10/33, обзор ВС 29.05.2024; research-notes |
| R03 | ✓ | Нет выдуманных сумм морального вреда и процентов |
| R04 | ✓ | FAQ: первое предложение — прямой ответ |
| E01 | ✓ | Угол: личные права и требования, не гайд по переработке |
| E02 | ✓ | Практическая рекомендация в H2-секциях |
| E03 | ✓ | CTA на защиту авторских прав и юриста по ИС |
| Exp01 | ✓ | Режим B; учебный пример прямо назван учебным |
| Exp02 | ✓ | Тон research-notes, без fake case компании |
| Exp03 | ✓ | 0 slop hits |
| Ept01 | ✓ | Нет обещания исхода; ст. 1301 не подменяет ст. 1251 |
| Ept02 | ✓ | 3 услуги + 3 статьи блога |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS (21 extracted, 1 verified vs чужой fact-bank) | fact-check-report.json |
| link-verify | FAIL скрипта (24 links, 18 external SSL на VM); internal 6/6 = 200 | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | WARNING (0 клише, 3 over-long) | slop-detector-report.json |
| cannibalization | WARNING repo-wide, L232 не в списке | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| privacy `--all-lireate` | PASS (0 violations, L232 пустой список) | stdout |
| seo gate | OK (`{"ok": true}`) | stdout |

Запрошенный вызов `cannibalization_guard.py --article-dir …` скрипт не принимает (exit 2). Повтор: `python3 scripts/excalibur_blog_cannibalization_guard.py -o memory/blog/articles/L232-avtorstvo-imya-neprikosnovennost/cannibalization-report.json` → WARNING, exit 0, L232 нет среди 36 issues.

Utility WARN (не блокер): `meta_ab.title_seo` без словоформы «имя» (в title есть «имени»); `char_count=29151` вне устаревшего коридора 8500–9500. Регламент ARTICLE_GUIDE для Lireate этот коридор отменил.

## Link verify

- total: 24, failed_count скрипта: 18
- внутренние 200: `/kak_dokazat_avtorstvo_i_isklyuchitelnoe_pravo_v_sude/`, `/kompensatsiya_za_narushenie_avtorskih_prav_kak_podgotovit_raschet/`, `/dogovory/`, `/srok_deystviya_avtorskogo_prava/`, `/zashchita_avtorskih_prav/`, `/yurist_po_intellektualnoy_sobstvennosti/`
- 18 уникальных URL consultant.ru / storage.consultant.ru: локальный `link_verify` / curl / urllib — `SSL: UNEXPECTED_EOF_WHILE_READING`; DNS отдаёт адрес из 198.18.0.0/15
- те же URL открываются через внешний fetch: ст. 1228, 1250, 1251, 1252, 1255, 1257, 1265 (включая п. 3), 1266, 1267, 1270, 1282, 1300, 1301, 151; ППВС № 10 п. 32 и п. 87; ППВС № 33 п. 54; обзор ВС 29.05.2024 п. 30
- замена рабочих правовых ссылок из-за сетевого сбоя этой VM не делалась

## ARTICLE_GUIDE (ручная проверка)

| Проверка | Результат |
|----------|-----------|
| ≥1800 слов, лучше 2500–3500 | 3153 |
| ≥6 H2 без FAQ, ориентир 12 | 12 |
| FAQ 5–7 | 7 |
| primary в первом абзаце | да |
| seo_title ≤ 60 | 45 |
| description 120–160 | 151 |
| нет `<h1>` / `<title>` | да |
| нет служебных кодов L232 в тексте, seo_title, description | да |
| угол: авторство, имя, неприкосновенность | да; переработка только отграничена |
| блок «Коротко», таблица, учебный пример | да |
| 2–4 ссылки на услуги, 2–3 на блог | 3 услуги + 3 статьи, все HTTP 200 |

Ручная сверка фактов: п. 1 и п. 3 ст. 1265, ст. 1266–1267, п. 1 ст. 1251, п. 87 ППВС № 10, п. 54 ППВС № 33, обзор ВС 29.05.2024 п. 30 (фото без имени и с чужим логотипом; служебное фото) — совпадают с источниками.

## GEO QA fixes applied

- ссылка «п. 32» ППВС № 10 вела на раздел «Авторское право» (там п. 87). Поставлена страница общих положений: `.../LAW_323470/43aaf13dab686e10fefdb4ac1f79c32a2fdfef3b/`
- полный рерайт не требуется

## Gate

**PASS** — директор может запускать cover || schema. Текстовых блокеров нет.
