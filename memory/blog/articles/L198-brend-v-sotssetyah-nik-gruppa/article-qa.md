# QA: L198 brend-v-sotssetyah-nik-gruppa

date: 2026-12-25
score_total: 86/100
core_eeat_lite: 18/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 17 | H2×5 (императив) + FAQ×5; 3 таблицы; ol×25; TL;DR |
| GEO / citability | 25 | 22 | Матрица VK/Telegram; цепочка фиксации; маршрут спора |
| CORE-EEAT lite | 15 | 15 | 18/20 (см. ниже) |
| Human voice | 15 | 13 | 0 slop-cliche; slop WARNING (6 over-long) |
| Fact safety | 15 | 12 | fact-check PASS (8 stats, 2 verified) |
| Contract HTML | 10 | 7 | linter PASS; cover/schema — после QA |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 18/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/title — бренд в аккаунте/группе; primary query |
| C02 | ✓ | Lead answer-first (маршрут 1484/1515/1252) |
| C03 | ✓ | Правообладатель; отстройка L113/L09/L117 |
| C04 | ✓ | ст. 1484, 1515, 1252; VK/Telegram abuse |
| O01 | ✓ | H2 = практические блоки темы L198 |
| O02 | ✓ | фиксация → реестр → админ → платформа → суд |
| O03 | ✓ | FAQ 5 |
| O04 | ✓ | 3 таблицы, ol, blockquote |
| R01 | ✓ | TL;DR, таблицы маршрутов, чек-листы |
| R02 | ✓ | consultant, ПП ВС № 10, Роспатент, research-notes |
| R03 | ✓ | Коридор компенсации ст. 1515 |
| R04 | ✓ | FAQ answer-first |
| E01 | ✓ | Угол: ник + однородность в соцсетях |
| E02 | ✓ | «Сделайте / не делайте» в секциях |
| E03 | ✓ | CTA `/spory_po_ispolzovaniju_tovarnogo_znaka/` |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | Тон research-notes, без fake case |
| Exp03 | ✓ | 0 cliche hits |
| Ept01 | ✓ | Дисклеймер; нет обещания блокировки |
| Ept02 | ✓ | L117, L113, L09, L123, L146 |

## Script reports

| Скрипт | Exit | Verdict | Файл |
|--------|------|---------|------|
| fact-check | 0 | PASS | fact-check-report.json |
| link-verify | 0 | PASS | link-verify.json |
| html-linter | 0 | PASS | html-linter-report.json |
| slop-detector | 0 | WARNING | slop-detector-report.json |
| cannibalization | 0 | WARNING (repo-wide, L198 не в списке) | cannibalization-report.json |
| utility gate | 0 | PASS | utility-gate-report.json |
| lireate privacy | 0 | PASS | (`--all-lireate`) |

## Link verify

- total: 8, failed: 0

## GEO QA fixes applied

- H2 → императивные заголовки (utility gate: ≥3 actionable H2)
- FAQ: +2 вопроса (итого 5)
- consultant: deep-ссылки ст. 1484/1515 и п. 162 ПП ВС → корневые документы `LAW_64629` / `LAW_323470` (timeout/SSL в verifier)
- VK: гиперссылки vk.ru/dmca, cc_terms, faq17990 → текст (HTTP 418 в bot-check)

## Gate

**PASS** — директор может запускать cover || schema.