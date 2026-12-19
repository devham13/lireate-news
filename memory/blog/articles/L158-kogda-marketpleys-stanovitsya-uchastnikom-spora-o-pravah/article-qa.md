# QA: L158 kogda-marketpleys-stanovitsya-uchastnikom-spora-o-pravah

date: 2026-12-19
score_total: 86/100
core_eeat_lite: 17/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 17 | H2×5 action-oriented + FAQ 3 (бриф) |
| GEO / citability | 25 | 22 | TL;DR 1253.1, таблицы, ol×8, СИП/КС ссылки |
| CORE-EEAT lite | 15 | 14 | 17/20 |
| Human voice | 15 | 12 | slop WARNING (11 long sentences) |
| Fact safety | 15 | 12 | fact-check PASS |
| Contract HTML | 10 | 9 | linter PASS, ~9155 симв., collage-v1 |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 17/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | Primary в lead и title_aeo |
| C02 | ✓ | TL;DR answer-first |
| C03 | ✓ | Правообладатель / селлер на МП |
| C04 | ✓ | ст. 1253.1, 289-ФЗ, КС 39-П, СИП |
| O01 | ✓ | H2 «Как…» по брифу |
| O02 | ✓ | роль → продавец → уведомление → реакция → иск |
| O03 | ✓ | FAQ 3 из брифа |
| O04 | ✓ | ol, таблицы, blockquote, collage |
| R01 | ✓ | Standalone секции |
| R02 | ✓ | consultant.ru + internal 200 |
| R03 | ✓ | Нормы со ссылками |
| R04 | ✓ | FAQ action-ответы |
| E01 | ✓ | Угол посредник vs ответчик (MP cluster) |
| E02 | ✓ | Сделайте / Не делайте |
| E03 | ✓ | CTA `/zashchita_avtorskih_prav/` (live 200) |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes |
| Exp03 | ✓ | 0 slop cliches |
| Ept01 | ✓ | Дата 19.12.2026 |
| Ept02 | ✗ | Wordstat недоступен в research |

## Script reports

| Скрипт | Exit | Verdict | Файл |
|--------|------|---------|------|
| excalibur_blog_fact_checker.py | 0 | PASS | fact-check-report.json |
| excalibur_blog_link_verify.py | 0 | pass | link-verify.json |
| excalibur_blog_html_linter.py | 0 | PASS | html-linter-report.json |
| excalibur_blog_slop_detector.py | 0 | WARNING | slop-detector-report.json |
| excalibur_blog_cannibalization_guard.py | 0 | WARNING (repo-wide) | cannibalization-report.json |
| excalibur_blog_utility_gate.py | 0 | PASS | utility-gate-report.json |
| lireate_privacy_link_policy.py --all-lireate | 0 | pass | (stdout) |
| char_count (plain) | — | 9155 | article.meta.json |

## GEO QA fixes applied

- CTA `/zashchita_ip_na_marketpleysah/` (404) → `/zashchita_avtorskih_prav/` (`shared/lireate-sitemap-static.json`); `target_service` + `cta_path` в meta
- H2 переименованы в action («Как оценить…», «Как собрать…») — utility gate PASS
- `base.garant.ru` (403) → номера С01-* без битых ссылок + podborka consultant.ru
- `meta_ab.title_seo` — ключ «как оценить» из primary_query

## Gate

**PASS** — готово к cover||schema (collage-v1 inline-specs на месте).

=== EXCALIBUR BLOG GEO QA ===