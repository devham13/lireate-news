# QA: L109 kak-dokazat-narushenie-patenta-analiz-obekta-i-dokazatelstva

date: 2026-12-03
score_total: 83/100
core_eeat_lite: 17/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×5, FAQ×7, таблица×2, ol×6, TL;DR blockquote |
| GEO / citability | 25 | 22 | claim chart, workflow blockquote, «Сделайте / не делайте», ст. 1358 / п. 123–124 ПП ВС № 10 |
| CORE-EEAT lite | 15 | 14 | 17/20 (см. ниже) |
| Human voice | 15 | 12 | 0 AI-slop; −3 over-long (4) |
| Fact safety | 14 | 10 | fact-check PASS (1 verified, 7 unverified по fact-bank) |
| Contract HTML | 10 | 9 | linter PASS, collage figure, char_count 8568 ✓ |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 17/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/title — доказательства нарушения патента, claim chart |
| C02 | ✓ | Lead + TL;DR без «в этой статье» |
| C03 | ✓ | Правообладатель, юрист до иска |
| C04 | ✓ | 1354, 1358, 1359, 1398, ПП ВС № 10, АПК ст. 82 |
| O01 | ✓ | H2 = исследовательский action_outline |
| O02 | ✓ | охрана → объект → claim chart → документы → экспертиза → суд |
| O03 | ✓ | FAQ 7 |
| O04 | ✓ | таблица×2, ol×6+, blockquote×3 |
| R01 | ✓ | Standalone блоки в H2-секциях |
| R02 | ✓ | consultant.ru, searchplatform, cpse.ru — research-notes |
| R03 | ✓ | Тесты по п. 3 ст. 1358, развилка ИЗ/ПМ |
| R04 | ✓ | FAQ: ответ в первых предложениях |
| E01 | ✓ | Угол истца vs L110 (претензия), L43/L111 (оспаривание выдачи) |
| E02 | ✓ | «Сделайте / не делайте» по секциям |
| E03 | ✓ | CTA `/patent`, рубрика category=20 |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes, таблица тестов |
| Exp03 | ✓ | 0 slop hits |
| Ept01 | ✓ | Не юрконсультация, дата 03.12.2026 |
| Ept02 | ✗ | −1: близость к L110 по кластеру «нарушение патента» (разные intent) |

## Script reports

| Скрипт | Verdict | Exit | Файл |
|--------|---------|------|------|
| html-linter | PASS | 0 | html-linter-report.json |
| link-verify | PASS | 0 | link-verify.json |
| slop-detector | PASS | 0 | slop-detector-report.json |
| cannibalization | WARNING (repo-wide, не L109) | 0 | cannibalization-report.json |
| utility gate | PASS | 0 | utility-gate-report.json |
| fact-check | PASS | 0 | fact-check-report.json |
| lireate privacy | PASS | 0 | (`--all-lireate`) |

## Link verify

- total: 15, failed: 0
- site-base: публичный домен Lireate (`LIREATE_PUBLIC_SITE_URL`)
- fix (GEO QA): `www.fips.ru/registers-web/` (403) → `searchplatform.rospatent.gov.ru/patents` (×4)

## GEO QA fixes applied

1. Дополнен lead: п. 3 ст. 1359 (право на иск лицензиата).
2. `char_count` 8450 → 8568 (utility gate без WARN).
3. Внешние ссылки на реестр: Поисковая платформа патентов (HTTP 200).

## Gate

**PASS** — директор может запускать cover || schema.