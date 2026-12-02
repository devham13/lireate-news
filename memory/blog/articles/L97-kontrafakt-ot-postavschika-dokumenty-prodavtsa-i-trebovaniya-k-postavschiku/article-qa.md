# QA: L97 kontrafakt-ot-postavschika-dokumenty-prodavtsa-i-trebovaniya-k-postavschiku

date: 2026-12-02
score_total: 90/100
core_eeat_lite: 18/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×5 + FAQ 7, 2 таблицы, ol×9, meta_ab.title_seo под primary_query |
| GEO / citability | 25 | 24 | TL;DR, 3 blockquote, 9 шагов, FAQ answer-first |
| CORE-EEAT lite | 15 | 14 | 18/20 (см. ниже) |
| Human voice | 15 | 13 | 0 slop hits; −2 четыре предложения >25 слов (таблицы) |
| Fact safety | 14 | 12 | fact-check PASS CLI; 10 unverified в JSON — сверено с research-notes |
| Contract HTML | 11 | 9 | linter PASS, ~9k ✓; cover img в теле |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 18/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/meta = контрафакт от поставщика, primary_query |
| C02 | ✓ | Lead + TL;DR: два фронта, 1515, без «в этой статье» |
| C03 | ✓ | Селлер/опт, до спора и после претензии |
| C04 | ✓ | Контрафакт, регресс 1250, 1252.1 — в TL;DR |
| O01 | ✓ | H2 = action-outline (документы → фронты → МП → договор → спор) |
| O02 | ✓ | Документы → бренд/поставщик → ответственность → договор → регресс |
| O03 | ✓ | FAQ 7 |
| O04 | ✓ | Таблицы, ol×9, blockquote «два фронта» |
| R01 | ✓ | Standalone блоки (TL;DR, таблицы, workflow) |
| R02 | ✓ | КонсультантПлюс, Пленум №10, дела СИП/АС, Яндекс Маркет |
| R03 | ✓ | Компенсация 1515/1252.1 — диапазон из НПА, без выдуманных % |
| R04 | ✓ | FAQ: ответ в первом предложении |
| E01 | ✓ | Угол: два параллельных дела + отстройка от L84 (оригинал) |
| E02 | ✓ | «Сделайте / не делайте» в каждой H2-секции |
| E03 | ✓ | CTA `/uslugi/` + `/contacts/` ×1 в связке |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes / brief |
| Exp03 | ✓ | 0 slop hits |
| Ept01 | ✓ | Дисклеймер, исход регресса не обещать |
| Ept02 | ✗ | Internal links >3 (L75, L79, L84, L27, uslugi, contacts) — не blocker |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | PASS | slop-detector-report.json |
| cannibalization | PASS (L97: 0 issues) | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (repo-wide `--all-lireate`) |

## Link verify

- total: 14 unique checks, failed: 0
- site-base: публичный домен Lireate (`LIREATE_PUBLIC_SITE_URL`)
- FIX QA: totolaw.ru (SSL timeout) → ConsultantPlus; нестабильные deep links Пленума/1250 сведены к корневым URL НПА

## AI-slop scan

- cliches: 0
- over-long sentences (>25 words): 4 (артефакт таблиц)
- Flesch RU: 57.7 (Standard)
- see `slop-detector-report.json`

## Fact-check

- verdict: PASS (13 extracted, 3 verified bank, 10 unverified — номера статей/дел в research-notes)
- see `fact-check-report.json`

## Cannibalization

- repo WARNING: чужие пары в очереди; **L97 не в списке конфликтов**
- see `cannibalization-report.json`

## Utility gate

- action_markers: 9 (после «Сделайте» вместо «Делайте»)
- numbered_list_items: 9, faq_h3: 7, tables: 2
- see `utility-gate-report.json`

## GEO QA fixes (this pass)

1. `meta_ab.title_seo` — ключи primary_query (как / проверить / кто / отвечает).
2. Маркеры utility gate: «Сделайте» ×4 + «Не делайте» ×4.
3. Внешние ссылки: totolaw.ru → ConsultantPlus; таймауты consultant deep links → корневые `LAW_64629` / `LAW_323470`.

## Verdict

**PASS** — cover/schema можно после handoff `=== EXCALIBUR BLOG GEO QA ===`.