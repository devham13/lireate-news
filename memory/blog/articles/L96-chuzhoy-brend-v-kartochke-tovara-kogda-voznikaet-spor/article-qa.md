# QA: L96 chuzhoy-brend-v-kartochke-tovara-kogda-voznikaet-spor

date: 2026-12-02
score_total: 88/100
core_eeat_lite: 18/20
link_verify: pass
utility_gate: pass
verdict: PASS

| lireate_collage_[REDACTED]_gate.py | PASS |

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×6 + FAQ 7, 2 таблицы, ol×9, матрица полей |
| GEO / citability | 25 | 24 | TL;DR, 4 blockquote, workflow, FAQ answer-first |
| CORE-EEAT lite | 15 | 14 | 18/20 (см. ниже) |
| Human voice | 15 | 13 | 0 slop hits; −2 шесть предложений >25 слов (таблицы в тексте) |
| Fact safety | 14 | 12 | fact-check PASS CLI; 10 unverified в JSON — сверено с research-notes |
| Contract HTML | 11 | 9 | linter PASS, ~8.7k ✓; −2 нет `<img>` с alt (ожидается cover) |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 18/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/meta = чужой бренд в карточке, primary_query |
| C02 | ✓ | Lead + TL;DR: карточка, 1484, без «в этой статье» в первой фразе |
| C03 | ✓ | Селлер WB/Ozon, до/после жалобы |
| C04 | ✓ | ТЗ, индивидуализация, 1487 vs 1484 — в lead и TL;DR |
| O01 | ✓ | H2 = action_outline (карта полей → документы → ответ) |
| O02 | ✓ | Логика: поля → формулировки → текст/фото → документы → срок |
| O03 | ✓ | FAQ 7 |
| O04 | ✓ | Таблицы, ol×9, blockquote workflow |
| R01 | ✓ | Standalone блоки (TL;DR, схема, workflow) |
| R02 | ✓ | КонсультантПлюс, Пленум №10, Роспатент, дела СИП/АС |
| R03 | ✓ | Сроки и дела — из research-notes, без выдуманных % |
| R04 | ✓ | FAQ: ответ в первом предложении |
| E01 | ✓ | Матрица элемент→риск; отстройка от L27/L84/L09 |
| E02 | ✓ | «Делайте / не делайте» в каждой H2 |
| E03 | ✓ | CTA `/uslugi/` ×1 |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes / brief |
| Exp03 | ✓ | 0 slop hits |
| Ept01 | ✓ | Дисклеймер, исход не обещать |
| Ept02 | ✗ | Internal links >3 (L84, L27, L75, L09, /uslugi) — избыточно, не blocker |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | WARNING (acceptable) | slop-detector-report.json |
| cannibalization | PASS (L96: 0 issues) | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (repo-wide `--all-lireate`) |

## Link verify

- total: 12, failed: 0
- site-base: публичный домен Lireate (`LIREATE_PUBLIC_SITE_URL`)

## AI-slop scan

- cliches: 0
- over-long sentences (>25 words): 6 (часть — артефакт таблиц без разметки абзацев)
- Flesch RU: 58.4 (Standard)
- see `slop-detector-report.json`

## Fact-check

- verdict: PASS (15 extracted, 5 verified bank, 10 unverified номера статей/дел — нормы в research-notes)
- see `fact-check-report.json`

## Cannibalization

- repo WARNING: 15 чужих пар; **L96 не в списке**
- see `cannibalization-report.json`

## Fix cycle

- cycle 1: GEO QA — `meta_ab.title_seo` дополнен primary_query keywords
- cycle 2: не требовался

## Optional (не blocker)

- `<img>` с alt после cover

## Schema ready (handoff для schema-агента)

BlogPosting: pending | FAQPage: yes (7) | HowTo: no (ol workflow есть) | Review: no | author_id: pending registry