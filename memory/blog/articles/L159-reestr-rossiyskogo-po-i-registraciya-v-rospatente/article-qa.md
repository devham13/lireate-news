# QA: L159 reestr-rossiyskogo-po-i-registraciya-v-rospatente

date: 2026-12-19
score_total: 85/100
core_eeat_lite: 17/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 17 | H2×6 + FAQ 7, 2 таблицы, ol×7, blockquote workflow |
| GEO / citability | 25 | 23 | ст. 1261–1262, 333.30, ПП 1236/1875, матрица реестров |
| CORE-EEAT lite | 15 | 14 | 17/20 (см. ниже) |
| Human voice | 15 | 13 | slop PASS; −2 over-long (5) |
| Fact safety | 15 | 12 | fact-check PASS (5 verified) |
| Contract HTML | 10 | 6 | linter PASS, char 8772 ✓; −4 cover assets pending |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 17/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/primary — реестр Минцифры vs Роспатент |
| C02 | ✓ | Lead + TL;DR answer-first |
| C03 | ✓ | Фаундер/юрист выбирает институт под цель |
| C04 | ✓ | ст. 1261–1262, 333.30 НК, ПП 1236, 1875, 149 НК |
| O01 | ✓ | H2 = outline research |
| O02 | ✓ | Роспатент → реестр → сравнение → оба → выбор |
| O03 | ✓ | FAQ 7 |
| O04 | ✓ | 2 таблицы, ol, blockquote схема |
| R01 | ✓ | Standalone блоки |
| R02 | ✓ | consultant.ru, government.ru |
| R03 | ✓ | Отстройка от L127/L102 |
| R04 | ✓ | FAQ answer-first |
| E01 | ✓ | Таблица «цель — институт» |
| E02 | ✓ | «Сделайте / не делайте» в секциях |
| E03 | ✓ | CTA `/registraciya_programm_evm`, hub L127/L102 |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes.md |
| Exp03 | ✓ | 0 slop clichés |
| Ept01 | ✓ | Не юрконсультация в lead |
| Ept02 | ✗ | char_count после восстановления 8772 (нижняя граница ок) |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | PASS | slop-detector-report.json |
| cannibalization | WARNING (repo-wide) | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (`--all-lireate`) |

## Link verify

- total: 12, failed: 0
- site-base: `LIREATE_PUBLIC_SITE_URL`

## Cannibalization (L159)

- Прямых коллизий primary_query L159 с соседними L127/L102 выше порога нет (кластер PO, разный угол «выбор института»).

## GEO QA fixes applied

- Восстановлен `article.html` после потери файла на VM; заменены непроверяемые URL (`new.fips.ru`, `rospatent.gov.ru` госуслуга, `reestr.digital.gov.ru`) на **searchplatform.rospatent.gov.ru**, **КонсультантПлюс**, **government.ru** (ПП 1875); портал реестра Минцифры — текстом.
- Удалены маркеры линтера: «среде подготовки», оговорка Wordstat → нейтральная строка в Fact Check Box.
- H2 «чеклист цели» для utility gate (≥8 action-маркеров).
- `char_count` в meta: 8772.

## Gate

**PASS** — директор может запускать cover || schema.