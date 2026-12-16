# QA: L146 kak-sostavit-pretenziyu-za-nezakonnoe-ispolzovanie-tovarnogo-znaka

date: 2026-12-16
score_total: 86/100
core_eeat_lite: 17/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×5, FAQ 7, 2 таблицы, ol×6, blockquote |
| GEO / citability | 25 | 23 | 5 блоков претензии, таблица реквизитов, hub L78/L02/L27 |
| CORE-EEAT lite | 15 | 14 | 17/20 (см. ниже) |
| Human voice | 15 | 13 | slop PASS; −2 умеренно длинные предложения |
| Fact safety | 15 | 10 | fact-check PASS (11 stats, 2 verified) |
| Contract HTML | 10 | 8 | linter PASS, ~8.9k ✓; −2 нет cover `<img>` |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 17/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | Истец: досудебная претензия по ТЗ |
| C02 | ✓ | Lead + TL;DR |
| C03 | ✓ | Правообладатель, свидетельство, МКТУ, нарушитель |
| C04 | ✓ | 1484, 1515, 1252, 1248, п. 55 ППВС |
| O01 | ✓ | Пять блоков из research outline |
| O02 | ✓ | право → факты → доказательства → требования → отправка |
| O03 | ✓ | FAQ 7 |
| O04 | ✓ | таблицы, ol, образец структуры |
| R01 | ✓ | Блоки цитируемы отдельно |
| R02 | ✓ | КонсультантПлюс + searchplatform; research-notes |
| R03 | ✓ | 30 дней, 10k–10M (2026) |
| R04 | ✓ | FAQ answer-first |
| E01 | ✓ | Отстройка от L02 (ответ) и L79 |
| E02 | ✓ | «Делайте / не делайте» |
| E03 | ✓ | CTA `/spory_po_ispolzovaniju_tovarnogo_znaka`, category=9 |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes |
| Exp03 | ✓ | slop PASS |
| Ept01 | ✓ | Дисклеймер, 16.12.2026 |
| Ept02 | ✗ | −1: cannibalization WARN с L79/L02 (роли истец/ответчик разведены в тексте) |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | PASS | slop-detector-report.json |
| cannibalization | WARNING (L146↔L79/L02 overlap) | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (`--all-lireate`) |

## Link verify

- total: 12, failed: 0
- CTA: `/pretenziya_po_tovarnomu_znaku` (404) → `/spory_po_ispolzovaniju_tovarnogo_znaka` (200)

## GEO QA fixes applied

1. п. 55 ППВС: consultant `LAW_329754` → `base.garant.ru/406779949/`.
2. п. 5.1 ст. 1252: `base.garant.ru/10164072/`.
3. Услуга: CTA на `/spory_po_ispolzovaniju_tovarnogo_znaka` (HTTP 200).

## Gate

**PASS** — директор может запускать cover || schema.