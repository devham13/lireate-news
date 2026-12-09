# QA: L121 kompensatsiya-za-narushenie-prav-chto-proverit-po-deystvuyushchey-redaktsii-zakona

date: 2026-12-09
score_total: 86/100
core_eeat_lite: 18/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×6 (5 actionable + FAQ), FAQ 7, 2 таблицы, ol×9 |
| GEO / citability | 25 | 24 | TL;DR ст. 4 / п. 25 ППВС / 1252.1 / ФЗ 214-ФЗ; таблица спецнорм; hub L81/L92/L76 |
| CORE-EEAT lite | 15 | 15 | 18/20 (см. ниже) |
| Human voice | 15 | 14 | 0 slop; −1 over-long (5) |
| Fact safety | 15 | 11 | fact-check PASS (20 stats, 5 verified bank) |
| Contract HTML | 10 | 8 | linter PASS, ~8.6k ✓; −2 cover pending |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 18/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/title — компенсация, редакция закона 2026 |
| C02 | ✓ | Lead + TL;DR answer-first |
| C03 | ✓ | Сторона с претензией/иском на 5 млн и старой ст. 1252 |
| C04 | ✓ | ФЗ 214-ФЗ, ст. 4, 1252.1, 1301/1515/1406.1, п. 25/56/59-61 ППВС № 10 |
| O01 | ✓ | H2 = research outline (action-формулировки) |
| O02 | ✓ | даты → спецнорма → способ → переход 04.01.2026 → практика → FAQ |
| O03 | ✓ | FAQ 7 |
| O04 | ✓ | 2 таблицы, ol×2, blockquote workflow |
| R01 | ✓ | Standalone блоки |
| R02 | ✓ | consultant.ru, garant.ru, kremlin.ru, внутренние hub |
| R03 | ✓ | Отстройка от L81/L92 (расчёт) и L76 (снижение) |
| R04 | ✓ | FAQ answer-first |
| E01 | ✓ | Фокус «редакция и потолки», не дубль расчётных листов |
| E02 | ✓ | «Делайте / не делайте» в секциях |
| E03 | ✓ | CTA `/uslugi`, hub L81/L92/L76 |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes |
| Exp03 | ✓ | 0 slop |
| Ept01 | ✓ | Не юрконсультация, исход спора не гарантирован |
| Ept02 | ✓ | L81, L92, L76, L120 |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | PASS | slop-detector-report.json |
| cannibalization | WARNING (repo-wide, L121 не в списке) | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (`--all-lireate`) |

## Link verify

- total: 18, failed: 0

## GEO QA fixes applied

- Исправления в `article.html` не потребовались — первый прогон скриптов PASS.

## Gate

**PASS** — директор может запускать cover || schema.