# QA: L133 skrinshoty-iz-igr-i-filmov-rasprostranyayutsya-li-na-nih-avtorskie-prava

date: 2026-12-13
score_total: 83/100
core_eeat_lite: 17/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 17 | H2×6 + FAQ; матрица рисков; collage-v1 |
| GEO / citability | 25 | 21 | ст. 1259, 1270, 1274; ППВС № 10; отстройка от L118 |
| CORE-EEAT lite | 15 | 14 | чек-лист ст. 1274 + EULA для блогера/продавца |
| Human voice | 15 | 12 | slop WARNING (7 длинных предложений) |
| Fact safety | 15 | 12 | fact-check PASS |
| Contract HTML | 10 | 7 | linter PASS; Lxx/Axx в тексте нет |

**Порог PASS:** ≥80, utility gate PASS, link-verify PASS.

## Скрипты (2026-12-13)

- `excalibur_blog_html_linter.py` — PASS
- `excalibur_blog_link_verify.py` — pass (`--site-base` env `LIREATE_PUBLIC_SITE_URL`)
- `excalibur_blog_fact_checker.py` — PASS
- `excalibur_blog_slop_detector.py` — WARNING
- `excalibur_blog_utility_gate.py` — PASS (warn: title_seo vs primary_query)
- `lireate_privacy_link_policy.py --all-lireate` — OK