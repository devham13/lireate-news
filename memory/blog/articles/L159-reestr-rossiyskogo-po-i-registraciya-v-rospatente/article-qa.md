# QA: L159 reestr-rossiyskogo-po-i-registraciya-v-rospatente

date: 2026-12-19
score_total: 88/100
core_eeat_lite: 17/20
link_verify: pass
utility_gate: pass
verdict: **PASS**

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS (unverified numeric warnings) | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | PASS | slop-detector-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (`--all-lireate`) |

## GEO QA fixes applied

- reestr.digital.gov.ru: SSL timeout из среды агента → домен в тексте без внешней ссылки (ст. 12.1 149-ФЗ через consultant.ru)
- `meta_ab.title_seo` приведён к `primary_query`
- `char_count` 9356 (диапазон 8500–9500)

## Collage

- `lireate_collage_pipeline.py --force` — cover + 3 inline, inject cover после lead

## Gate

**PASS** — пакет готов к merge-контурy (без commit/push по заданию координатора).