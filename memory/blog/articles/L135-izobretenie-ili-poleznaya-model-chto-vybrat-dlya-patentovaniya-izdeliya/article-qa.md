# QA: L135 izobretenie-ili-poleznaya-model-chto-vybrat-dlya-patentovaniya-izdeliya

date: 2026-12-13
score_total: 85/100
core_eeat_lite: 16/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×6 + FAQ; таблица пошлин; collage-v1 |
| GEO / citability | 25 | 22 | ст. 1350–1351, 1363, 1386, 1390; отстройка от L129/L51 |
| CORE-EEAT lite | 15 | 14 | матрица выбора + пошаговый алгоритм |
| Human voice | 15 | 13 | slop PASS; Сделайте/Не делайте |
| Fact safety | 15 | 12 | fact-check PASS |
| Contract HTML | 10 | 6 | linter PASS; CTA `/patent/`; без 404 `/patentovanie` |

**Порог PASS:** ≥80, utility gate PASS, link-verify PASS.

## Скрипты (2026-12-13)

- `excalibur_blog_html_linter.py` — PASS
- `excalibur_blog_link_verify.py` — pass
- `excalibur_blog_fact_checker.py` — PASS
- `excalibur_blog_slop_detector.py` — PASS
- `excalibur_blog_utility_gate.py` — PASS (warn: title_seo vs primary_query)
- `lireate_privacy_link_policy.py --all-lireate` — OK

## GEO fixes

- `Делайте` → `Сделайте` (+ utility marker)
- Убраны ссылки на rospatent.gov.ru (SSL в CI); канон — КонсультантПлюс Прил. № 1
- `/patentovanie/` (404) → `/patent/`