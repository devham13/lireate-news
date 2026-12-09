# QA: L123 pretenziya-zhaloba-platforme-ili-isk-kakoy-put-vybrat

date: 2026-12-09
score_total: 88/100
core_eeat_lite: 18/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×6 + FAQ; матрица 2 таблицы; ol×8; TL;DR |
| GEO / citability | 25 | 23 | Дерево п. 5.1 ст. 1252; таблица маршрутов; цепочка MP |
| CORE-EEAT lite | 15 | 15 | 18/20 (см. ниже) |
| Human voice | 15 | 13 | 0 slop; slop WARNING (8 over-long, таблицы в потоке) |
| Fact safety | 15 | 12 | fact-check PASS (12 stats, 3 bank) |
| Contract HTML | 10 | 7 | linter PASS; −3 cover/schema pending |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 18/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/title — претензия, жалоба, иск; primary query |
| C02 | ✓ | Lead answer-first (матрица маршрутов, не «в этой статье») |
| C03 | ✓ | Инициатор защиты ИС; отстройка от L75/L120 |
| C04 | ✓ | Претензия, п. 5.1 ст. 1252, ППС, ФАС |
| O01 | ✓ | H2 = h2_outline темы |
| O02 | ✓ | цель → досудебка → платформа → регуляторы → суд → шаги → FAQ |
| O03 | ✓ | FAQ 6 |
| O04 | ✓ | 2 таблицы, ol, blockquote decision tree |
| R01 | ✓ | Standalone блоки (TL;DR, дерево решений, цепочка MP) |
| R02 | ✓ | consultant, ППВС № 10, ipc.arbitr.ru; research-notes |
| R03 | ✓ | Коридор компенсации со ссылкой на ст. 1301/1515 |
| R04 | ✓ | FAQ answer-first |
| E01 | ✓ | Угол A03: матрица маршрутов (не ответ на претензию) |
| E02 | ✓ | «Сделайте / не делайте» в секциях |
| E03 | ✓ | CTA `/uslugi`, `/news?category=15` (≤3) |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | Тон research-notes, эксперт-блок без fake case |
| Exp03 | ✓ | 0 cliche hits |
| Ept01 | ✓ | Дисклеймер; жалоба MP не взыскивает |
| Ept02 | ✓ | L117, L116, L82, L74, L75, L120 |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | WARNING | slop-detector-report.json |
| cannibalization | WARNING (repo-wide, L123 не в списке) | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (`--all-lireate`) |

## Link verify

- total: 19, failed: 0

## GEO QA fixes applied

- `fips.ru` (403) → `patent-family.ru` (правила ППС), как в L71/L111
- длинный anchor ППВС № 10 (timeout) → `consultant.ru` LAW_323470 (корень)

## Gate

**PASS** — директор может запускать cover || schema.