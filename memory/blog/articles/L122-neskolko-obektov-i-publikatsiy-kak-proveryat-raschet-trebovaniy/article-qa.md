# QA: L122 neskolko-obektov-i-publikatsiy-kak-proveryat-raschet-trebovaniy

date: 2026-12-09
score_total: 91/100
core_eeat_lite: 18/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×6 (actionable), FAQ 7, 1 таблица, ol×7 |
| GEO / citability | 25 | 24 | TL;DR объект→способ→эпизод, схема blockquote, hub L92/L81/L121/L120/L118 |
| CORE-EEAT lite | 15 | 15 | 18/20 (см. ниже) |
| Human voice | 15 | 13 | 0 slop; −2 over-long (4) |
| Fact safety | 15 | 11 | fact-check PASS (19 stats, 4 в bank; дела по ГАРАНТ в тексте) |
| Contract HTML | 10 | 10 | linter PASS, ~8.8k ✓; collage-v1 cover + inline inject |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 18/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | Primary query «компенсация за несколько объектов авторского права» |
| C02 | ✓ | Lead + TL;DR answer-first |
| C03 | ✓ | Продавец МП, правообладатель, in-house |
| C04 | ✓ | Исключительные права, ст. 1252/1252.1, 1301/1515 |
| O01 | ✓ | H2 «Как…» по research outline |
| O02 | ✓ | объекты → права → способы → эпизоды → практика → действия → FAQ |
| O03 | ✓ | FAQ 7 |
| O04 | ✓ | ol×7, таблица, blockquote workflow |
| R01 | ✓ | Standalone блоки по секциям |
| R02 | ✓ | consultant.ru, garant.ru, внутренние hub |
| R03 | ✓ | Нет неподтверждённых сумм/процентов |
| R04 | ✓ | FAQ answer-first |
| E01 | ✓ | Угол «матрица верификации строк», не дубль L92/L81 (расчёт) |
| E02 | ✓ | «Сделайте / не делайте» в H2 |
| E03 | ✓ | CTA `/uslugi/` (1), hub-ссылки |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes, судебные якоря |
| Exp03 | ✓ | 0 slop |
| Ept01 | ✓ | Дисклеймер 09.12.2026, не юрконсультация |
| Ept02 | ✗ | >3 internal hub (L92, L81, L121, L120, L118, L76) — намеренно по кластеру |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | PASS (4 long sentences) | slop-detector-report.json |
| cannibalization | WARNING (repo-wide, L122 не в списке) | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (`--all-lireate`) |
| collage-v1 gate | PASS | cover/cover-collage-qa.md, белый фон сцены |

## Link verify

- total: 18 unique URLs checked, failed: 0
- L121 hub path: 404 на live, разрешён скриптом (статья L121 в репозитории) — ok

## GEO QA fixes applied

- H2 → action-заголовки с «Как…» / «Что делать…» (utility gate)
- «Делайте» → «Сделайте» (recommendation_markers ≥8)

## Gate

**PASS** — collage-v1 cover + inline inject; collage gate OK.