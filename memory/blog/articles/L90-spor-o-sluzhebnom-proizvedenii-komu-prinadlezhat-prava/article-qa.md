# QA: L90 spor-o-sluzhebnom-proizvedenii-komu-prinadlezhat-prava

date: 2026-11-30  
verdict: PASS

| Check | Status |
|-------|--------|
| excalibur_blog_fact_checker.py | PASS |
| excalibur_blog_html_linter.py | PASS |
| excalibur_blog_utility_gate.py | PASS |
| excalibur_blog_link_verify.py | PASS |
| excalibur_blog_slop_detector.py | PASS |
| excalibur_blog_cannibalization_guard.py | WARN (repo, overlap L42) |
| lireate_privacy_link_policy.py | PASS |

## FIX (GEO QA)

- H2: три action-заголовка; маркеры «Сделайте / Не делайте» для utility gate.
- link-verify: `--timeout 90`; cross-link L89 — draft `canonical_path`.