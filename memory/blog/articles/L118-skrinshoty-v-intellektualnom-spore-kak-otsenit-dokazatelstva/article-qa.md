# QA: L118 skrinshoty-v-intellektualnom-spore-kak-otsenit-dokazatelstva

date: 2026-12-08
score_total: 86/100
core_eeat_lite: 18/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×6+, FAQ 7, 2 таблицы, ol×3, blockquote workflow |
| GEO / citability | 25 | 24 | TL;DR п. 55 / п. 109 ППВС, матрица фактов, hub L117/L74 |
| CORE-EEAT lite | 15 | 15 | 18/20 (см. ниже) |
| Human voice | 15 | 13 | 0 slop; −2 over-long (4) |
| Fact safety | 15 | 12 | fact-check PASS (9 stats, 2 verified bank) |
| Contract HTML | 10 | 8 | linter PASS, ~8.5k ✓; −2 cover pending |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 18/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/title — скриншоты в споре об ИС, оценка доказательств |
| C02 | ✓ | Lead + TL;DR answer-first |
| C03 | ✓ | Правообладатель с готовой папкой скриншотов до претензии/суда |
| C04 | ✓ | п. 55, 109 ППВС, ст. 64/67 ГПК, С01-1306/2022, 07АП-11451/2021 |
| O01 | ✓ | H2 = research outline |
| O02 | ✓ | матрица → реквизиты → оспаривание → совокупность → пакет → FAQ |
| O03 | ✓ | FAQ 7 |
| O04 | ✓ | 2 таблицы, ol, blockquote |
| R01 | ✓ | Standalone блоки |
| R02 | ✓ | consultant, garant.kad, подборка заверения |
| R03 | ✓ | Кассация / СИП — ссылки на конкретные дела |
| R04 | ✓ | FAQ answer-first |
| E01 | ✓ | Отстройка от L117 (съёмка) и L89 (авторство в суде) |
| E02 | ✓ | «Делайте / не делайте» в секциях |
| E03 | ✓ | CTA `/uslugi`, `/contacts`, hub L74/L27 |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes |
| Exp03 | ✓ | 0 slop |
| Ept01 | ✓ | Не юрконсультация, исход спора не гарантирован |
| Ept02 | ✓ | L117, L74, L85, L27 |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | PASS | slop-detector-report.json |
| cannibalization | WARNING (repo-wide) | cannibalization-report.json |
| utility gate | PASS | utility-gate-report.json |
| lireate privacy | PASS | (`--all-lireate`) |

## Link verify

- total: 13, failed: 0

## Cannibalization (L118)

- WARNING: primary vs L89 secondary «доказательства авторских прав» — similarity 75% (отстройка в тексте: фокус на оценке скриншотов, не доказательстве авторства)

## GEO QA fixes applied

Нет — все скрипты PASS с первого прогона; `article.html` не менялся.

## Gate

**PASS** — директор может запускать cover || schema.