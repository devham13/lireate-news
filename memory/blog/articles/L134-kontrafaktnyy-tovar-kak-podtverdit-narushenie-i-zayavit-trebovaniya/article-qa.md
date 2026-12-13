# QA: L134 kontrafaktnyy-tovar-kak-podtverdit-narushenie-i-zayavit-trebovaniya

date: 2026-12-13
score_total: 86/100
core_eeat_lite: 17/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×6 + FAQ; workflow; collage-v1 |
| GEO / citability | 25 | 23 | ст. 1515, 1484; контрольная закупка; отстройка от МП/поставщика |
| CORE-EEAT lite | 15 | 15 | how-to правообладателя: доказательства → иск |
| Human voice | 15 | 13 | slop PASS; Сделайте/Не делайте |
| Fact safety | 15 | 12 | fact-check PASS |
| Contract HTML | 10 | 5 | linter PASS; GEO fix: egrul index.html, маркеры |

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
- ЕГРЮЛ: `https://egrul.nalog.ru/index.html`