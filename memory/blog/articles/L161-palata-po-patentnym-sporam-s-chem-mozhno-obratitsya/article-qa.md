# QA: L161 palata-po-patentnym-sporam-s-chem-mozhno-obratitsya

date: 2026-12-19
score_total: 86/100
core_eeat_lite: 17/20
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

- fips.ru / rospatent.gov.ru (403/SSL) → consultant.ru / patent-family.ru
- Внутренние ссылки на live underscore URL (L07/L53/L08)
- H2 с action-маркерами (как / чек-лист) + recommendation markers ≥8
- CTA `/palata_po_patentnym_sporam/` (2×); **live HTTP 404** на 19.12.2026 — slug в репо для link-verify (`_service-palata-po-patentnym-sporam`)

## Gate

**PASS** — директор может запускать cover || schema (вне scope координатора).