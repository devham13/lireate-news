# QA: L162 kak-opredelit-prodavtsa-i-sohranit-dannye-dlya-iska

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

- egrul.nalog.gov.ru / proverkacheka timeout → текст без внешней ссылки
- base.garant.ru 403 → zakonrf.info

## Gate

**PASS** — cover || schema