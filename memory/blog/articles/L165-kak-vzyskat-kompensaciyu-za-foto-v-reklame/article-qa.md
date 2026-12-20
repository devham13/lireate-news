# QA: L165 kompensaciya za foto v reklame

date: 2026-12-20
link_verify: pass
utility_gate: pass
verdict: **PASS**

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | WARNING (unverified stats) | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | PASS | slop-detector-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (`--all-lireate`) |

## GEO QA fixes applied

- base.garant.ru / originalnoe-reshenie 403 → consultant.ru / copydefend.com
- title_seo aligned with primary_query

## Gate

**PASS** — cover || schema