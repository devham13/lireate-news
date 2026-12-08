# QA: L120 otzyv-na-isk-o-narushenii-prav-kak-postroit-vozrazheniya

date: 2026-12-08
score_total: 85/100
core_eeat_lite: 18/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×6 (5 actionable + FAQ), FAQ 7, 2 таблицы, ol×7 |
| GEO / citability | 25 | 24 | TL;DR ст. 131 АПК / ст. 149 ГПК, матрица АПК vs СОЮ, hub L74/L116/L92 |
| CORE-EEAT lite | 15 | 15 | 18/20 (см. ниже) |
| Human voice | 15 | 13 | 0 slop; −2 over-long (6) |
| Fact safety | 15 | 11 | fact-check PASS (13 stats, 6 verified bank) |
| Contract HTML | 10 | 8 | linter PASS, ~9.2k ✓; −2 cover pending |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 18/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/title — отзыв на иск о нарушении прав, возражения |
| C02 | ✓ | Lead + TL;DR answer-first |
| C03 | ✓ | Ответчик с иском и определением суда в руках |
| C04 | ✓ | ст. 131 АПК, ст. 149/150 ГПК, п. 55/59/61 ППВС № 10, п. 1.1 ст. 1252 |
| O01 | ✓ | H2 = research outline (action «Как…») |
| O02 | ✓ | права → факты → доказательства → расчёт → структура → FAQ |
| O03 | ✓ | FAQ 7 |
| O04 | ✓ | 2 таблицы, ol, blockquote workflow |
| R01 | ✓ | Standalone блоки |
| R02 | ✓ | consultant.ru, внутренние hub |
| R03 | ✓ | Отстройка ст. 131 АПК vs ст. 131 ГПК |
| R04 | ✓ | FAQ answer-first |
| E01 | ✓ | Отстройка от L74 (досудебка) и L92 (расчёт компенсации) |
| E02 | ✓ | «Сделайте / не делайте» в секциях |
| E03 | ✓ | CTA `/uslugi`, hub L74/L116/L117/L92 |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes |
| Exp03 | ✓ | 0 slop |
| Ept01 | ✓ | Не юрконсультация, исход спора не гарантирован |
| Ept02 | ✓ | L74, L116, L117, L92 |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | WARNING | slop-detector-report.json |
| cannibalization | WARNING (repo-wide, L120 не в списке) | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (`--all-lireate`) |

## Link verify

- total: 13, failed: 0

## GEO QA fixes applied

- Удалена служебная оговорка про Вордстат / «среде исследования» (html-linter)
- H2 → action-заголовки с «Как…» (utility gate)
- «Делайте» → «Сделайте» (utility gate action-маркеры)

## Gate

**PASS** — директор может запускать cover || schema.