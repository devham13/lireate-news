# QA: L160 prishel-isk-za-kartinku-na-upakovke-tovara

date: 2026-12-19
score_total: 84/100
core_eeat_lite: 18/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Meta limits

| Поле | Значение | Лимит | OK |
|------|----------|-------|-----|
| seo_title | Иск за картинку на упаковке: как защититься (43) | ≤60 | ✓ |
| description | Пришёл иск за картинку на упаковке: … (139) | ≤160 | ✓ |
| body (plain) | 8701 | 8500–9500 | ✓ |

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×5 + FAQ 6, таблица, ol, blockquote TL;DR |
| GEO / citability | 25 | 23 | ст. 1250 п.3–4, 1252.1 п.7, цепочка поставка–типография, hub L150 |
| CORE-EEAT lite | 15 | 15 | 18/20 (см. ниже) |
| Human voice | 15 | 13 | 0 slop; −2 over-long (5) |
| Fact safety | 15 | 11 | fact-check PASS (11 stats, 2 verified bank) |
| Contract HTML | 10 | 4 | linter PASS; −6 cover/schema pending (не зона GEO QA) |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 18/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/seo — иск за картинку на упаковке, защита продавца |
| C02 | ✓ | Lead + TL;DR answer-first |
| C03 | ✓ | Ответчик с иском, поставщик/типография в цепочке |
| C04 | ✓ | ст. 1229, 1250, 1252.1, 1270, 1288, 1301 |
| O01 | ✓ | H2 по research outline |
| O02 | ✓ | происхождение → роль → документы → отзыв → FAQ |
| O03 | ✓ | FAQ 6 |
| O04 | ✓ | таблица документов, ol, workflow blockquote |
| R01 | ✓ | Standalone блоки |
| R02 | ✓ | consultant.ru, внутренние hub |
| R03 | ✓ | Отстройка от L150 (претензия за фото каталога) |
| R04 | ✓ | FAQ answer-first |
| E01 | ✓ | Режим B, продавец-ответчик |
| E02 | ✓ | Чеклисты «Соберите / Не делайте» |
| E03 | ✓ | CTA `/zashchita_avtorskih_prav/`, L150, L11 |
| Exp01 | ✓ | research-notes, СИП в фактах |
| Exp02 | ✓ | дата сверки 19.12.2026 |
| Exp03 | ✓ | 0 slop |
| Ept01 | ✓ | Не юрконсультация |
| Ept02 | ✓ | L120 отзыв, L92 компенсация — перекрёстные hub |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | PASS | slop-detector-report.json |
| cannibalization | WARNING (repo-wide; L160 не в списке коллизий) | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (`--all-lireate`) |

## Link verify

- total: 10, failed: 0

## GEO QA fixes applied

- CTA: `/zashchita_prav_na_dizayn/` → `/zashchita_avtorskih_prav/` (live 404 → 200)
- ст. 1252.1: deep `base.garant.ru/...` → consultant.ru (403 → 200)
- Блок достоверности: убрана ссылка на `base.garant.ru/10164072/` (403)
- `meta_ab.title_seo`: ключи primary_query для utility gate

## Gate

**PASS** — директор может запускать cover || schema.