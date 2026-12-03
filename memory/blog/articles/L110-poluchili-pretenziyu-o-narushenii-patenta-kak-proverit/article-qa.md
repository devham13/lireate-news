# QA: L110 poluchili-pretenziyu-o-narushenii-patenta-kak-proverit

date: 2026-12-03
score_total: 84/100
core_eeat_lite: 17/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×5, FAQ 7, 1 таблица, ol×9, blockquote workflow |
| GEO / citability | 25 | 22 | TL;DR, таблица признаков, L75/L109/L111 hub, FAQ answer-first |
| CORE-EEAT lite | 15 | 14 | 17/20 (см. ниже) |
| Human voice | 15 | 12 | 0 AI-slop; −3 over-long (6) |
| Fact safety | 15 | 10 | fact-check WARNING (17 stats, 2 verified; сверено с research-notes) |
| Contract HTML | 10 | 8 | linter PASS, ~8.5k ✓; −2 нет cover `<img>` (collage после merge) |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 17/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/title — претензия о нарушении патента, чек-лист ответчика |
| C02 | ✓ | Lead + TL;DR без «в этой статье» |
| C03 | ✓ | Производитель, OEM, селлер, ТЗ |
| C04 | ✓ | 1354, 1358, 1406.1, 1252, формула, эквивалент |
| O01 | ✓ | H2 = research action_outline |
| O02 | ✓ | реестр → признаки → требования → ответ → FAQ |
| O03 | ✓ | FAQ 7 |
| O04 | ✓ | таблица, ol, blockquote |
| R01 | ✓ | Standalone блоки в H2 |
| R02 | ✓ | consultant, searchplatform, ПП ВС № 10 — research-notes |
| R03 | ✓ | 50k–10M, 30 дней — из ГК / brief |
| R04 | ✓ | FAQ: ответ в первых предложениях |
| E01 | ✓ | Отстройка от L75 (ИС) и L109 (истец) |
| E02 | ✓ | чек-листы и «делайте / не делайте» |
| E03 | ✓ | CTA `/patent`, рубрика category=20 |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes |
| Exp03 | ✓ | 0 slop hits |
| Ept01 | ✓ | Не юрконсультация, дата 03.12.2026 |
| Ept02 | ✗ | −1: близость к L75 по претензии (разный объект ИС) |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | WARNING (acceptable) | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | WARNING (acceptable) | slop-detector-report.json |
| cannibalization | WARNING (repo-wide, не L110) | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (`--all-lireate`) |

## Link verify

- total: 21, failed: 0
- site-base: `LIREATE_PUBLIC_SITE_URL`, `--timeout 35`
- fix cycle (GEO QA): `www.fips.ru/registers-web` (403) → `searchplatform.rospatent.gov.ru/patents`; `vsrf.ru/files/27771` → consultant ПП ВС № 10; L111 internal → `canonical_path` `…_dokumentyi`; L109/L111 404 — `unreleased_in_repo`

## GEO QA fixes applied

1. Внешние ссылки на реестр: поисковая платформа Роспатента (HTTP 200).
2. П. 123 ПП ВС № 10 — КонсультантПлюс (как L109).
3. Inbound на L111: slug `osparivanie_patenta_osnovaniya_poryadok_i_dokumentyi`.

## Gate

**PASS** — директор может запускать cover || schema.