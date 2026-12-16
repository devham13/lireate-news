# QA: L145 prishlo-neskolko-pretenziy-za-foto-chto-delat

date: 2026-12-16
score_total: 84/100
core_eeat_lite: 17/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×6, FAQ 6, 2 таблицы, ol×10, blockquote workflow |
| GEO / citability | 25 | 22 | TL;DR матрица, таблица колонок, hub L86/L75/L117, FAQ answer-first |
| CORE-EEAT lite | 15 | 14 | 17/20 (см. ниже) |
| Human voice | 15 | 11 | 0 AI-slop; −4 over-long (9) |
| Fact safety | 15 | 11 | fact-check PASS (8 stats, 3 verified; research-notes) |
| Contract HTML | 10 | 8 | linter PASS, ~9.1k ✓; −2 нет cover `<img>` (collage после merge) |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 17/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/primary — несколько претензий за фото, матрица |
| C02 | ✓ | Lead + TL;DR без «в этой статье» |
| C03 | ✓ | Ответчик, правообладатель, матрица, эпизод |
| C04 | ✓ | 1252, 1252.1, 1270, 1301, ППВС № 10 |
| O01 | ✓ | H2 = action outline (research) |
| O02 | ✓ | объекты → матрица → документы → ответ → дубликаты → сроки |
| O03 | ✓ | FAQ 6 |
| O04 | ✓ | таблицы, ol, blockquote |
| R01 | ✓ | Standalone блоки в H2 |
| R02 | ✓ | ГАРАНТ + research-notes; ВС № 303-ЭС26-4459 |
| R03 | ✓ | 30 дней, 10k–10M (ред. 2026) |
| R04 | ✓ | FAQ: ответ в первых предложениях |
| E01 | ✓ | Отстройка от L86 (одно письмо) и L75 |
| E02 | ✓ | «Делайте / не делайте», чек-листы |
| E03 | ✓ | CTA `/zashchita_avtorskih_prav`, category=8 |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes |
| Exp03 | ✓ | 0 slop hits |
| Ept01 | ✓ | Не юрконсультация, дата 16.12.2026 |
| Ept02 | ✗ | −1: близость к L86 по фото-претензии (фокус на множественности) |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | WARNING (acceptable) | slop-detector-report.json |
| cannibalization | WARNING (repo-wide) | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (`--all-lireate`) |

## Link verify

- total: 13, failed: 0
- site-base: публичный URL сайта из env публикации

## GEO QA fixes applied

1. `vsrf.ru/files/27771` → `base.garant.ru/406779949/` (ППВС № 10).
2. Нестабильные consultant deep-link → `base.garant.ru/10164072/` и якорь ст. 1301 на ГАРАНТ.
3. Маркер `используйте` — utility gate (action-маркеры 8/8).
4. Достоверность: ссылка на ГАРАНТ (ч. 4 ГК).

## Gate

**PASS** — директор может запускать cover || schema.