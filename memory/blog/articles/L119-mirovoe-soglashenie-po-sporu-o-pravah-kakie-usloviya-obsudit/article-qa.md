# QA: L119 mirovoe-soglashenie-po-sporu-o-pravah-kakie-usloviya-obsudit

date: 2026-12-08
score_total: 86/100
core_eeat_lite: 18/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×6, FAQ 6, 2 таблицы, ol×5, ul×1, blockquote workflow |
| GEO / citability | 25 | 24 | TL;DR ст. 140–141 АПК, матрица объектов, hub L116/L74/L92 |
| CORE-EEAT lite | 15 | 15 | 18/20 (см. ниже) |
| Human voice | 15 | 13 | 0 slop; −2 over-long (5) |
| Fact safety | 15 | 12 | fact-check PASS (10 stats, 1 verified bank) |
| Contract HTML | 10 | 8 | linter PASS, char 9459 ✓; −2 cover assets pending |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 18/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/title — мировое в ИС-споре, условия переговоров |
| C02 | ✓ | Lead + TL;DR answer-first |
| C03 | ✓ | Стороны с иском/претензией до подписания мирового |
| C04 | ✓ | ст. 140–142 АПК, 1301/1515 ГК, ВАС № 4109/00, Пленум ВАС № 50 |
| O01 | ✓ | H2 = research outline |
| O02 | ✓ | объекты → платежи → снятие → расходы → полномочия → FAQ |
| O03 | ✓ | FAQ 6 |
| O04 | ✓ | 2 таблицы, ol×5, blockquote |
| R01 | ✓ | Standalone блоки |
| R02 | ✓ | consultant, garant, ipcmagazine |
| R03 | ✓ | ВАС 4109/00, практика СИП в тексте |
| R04 | ✓ | FAQ answer-first |
| E01 | ✓ | Отстройка от L74 (защита в суде) и L92 (расчёт компенсации) |
| E02 | ✓ | «Сделайте / не делайте» в секциях |
| E03 | ✓ | CTA `/uslugi`, hub L116/L74/L92 |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes |
| Exp03 | ✓ | 0 slop |
| Ept01 | ✓ | Не юрконсультация, утверждение не гарантировано |
| Ept02 | ✓ | L116, L74, L92 |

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

- total: 16, failed: 0
- site-base: `LIREATE_PUBLIC_SITE_URL`

## Cannibalization (L119)

- Записей с участием L119 в отчёте нет (primary_query не пересекается с соседними кластерами выше порога).

## GEO QA fixes applied

Нет — все скрипты PASS с первого прогона; `article.html` не менялся. `char_count` в meta: 9459 (≤9500).

## Gate

**PASS** — директор может запускать cover || schema.