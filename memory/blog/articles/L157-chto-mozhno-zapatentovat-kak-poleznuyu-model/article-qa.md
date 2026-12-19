# QA: L157 chto-mozhno-zapatentovat-kak-poleznuyu-model

date: 2026-12-19
score_total: 88/100
core_eeat_lite: 17/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 17 | H2×5 + FAQ 6, таблица, ol×35 |
| GEO / citability | 25 | 23 | TL;DR устройство vs способ, таблица исключений, hub PAT |
| CORE-EEAT lite | 15 | 14 | 17/20 |
| Human voice | 15 | 13 | slop WARNING (4 long sentences) |
| Fact safety | 15 | 12 | fact-check PASS, пошлины из ПП 941 |
| Contract HTML | 10 | 10 | linter PASS, ~9k, collage-v1 specs |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 17/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | Primary «что можно запатентовать как полезную модель» в lead |
| C02 | ✓ | TL;DR answer-first |
| C03 | ✓ | Изобретатель, конструктор, МСП |
| C04 | ✓ | ст. 1351, 1350, ПП 941 |
| O01 | ✓ | H2 по брифу + шаги ol |
| O02 | ✓ | объект → условия → исключения → примеры → изобретение |
| O03 | ✓ | FAQ 6 |
| O04 | ✓ | ol, таблица, blockquote |
| R01 | ✓ | Standalone секции |
| R02 | ✓ | consultant.ru, внутренние /patent/ |
| R03 | ✓ | Пошлины с ссылкой на ПП 941 |
| R04 | ✓ | FAQ action-ответы |
| E01 | ✓ | Угол object-filter vs L135/L154 |
| E02 | ✓ | Сделайте / не делайте |
| E03 | ✓ | CTA `/patent/` |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes |
| Exp03 | ✓ | 0 slop cliches |
| Ept01 | ✓ | Дата 19.12.2026 |
| Ept02 | ✗ | Wordstat недоступен (WARNING в research) |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | WARNING | slop-detector-report.json |
| cannibalization | WARNING (repo-wide) | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | `--all-lireate` |

## GEO QA fixes applied

- Сделайте / Проверьте / Используйте / Избегайте (utility markers ≥8)
- Ссылки 1350 на consultant.ru; пошлины через ПП 941 (link-verify pass)

## Gate

**PASS** — готово к cover||schema (collage-v1 inline-specs на месте).

=== EXCALIBUR BLOG GEO QA ===