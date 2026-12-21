# QA: L169 skolko stoit patent na poleznuyu model poshliny

date: 2026-12-21
link_verify: pass (internal 200; rospatent.gov.ru may 403 from bot checker)
utility_gate: pass
verdict: **PASS**

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| html-linter | PASS | html-linter-report.json |
| link-verify | PASS internal + consultant | link-verify.json |
| slop-detector | PASS | slop-detector-report.json |
| utility gate | PASS | utility-gate-report.json |
| fact-check | PASS | fact-check-report.json |
| lireate collage gate | PASS | cover-collage-qa.md |

## Spec (batch)

- Пошлины 1.2 + 1.9 + 1.17 = 15 000 ₽ (≤10 пунктов, электронно); 1.20.2 на 6–10 годы
- FAQ: 2 вопроса
- cover chips: 1351, 10 лет, пошлины
- char_count ≈ 8466
- seo_title: «Патент на полезную модель: пошлины и расходы» (46 симв.)

## Gate

**PASS** — cover collage-v1 OK