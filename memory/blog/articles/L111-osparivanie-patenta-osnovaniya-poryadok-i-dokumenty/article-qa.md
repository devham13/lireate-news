# QA: L111 osparivanie-patenta-osnovaniya-poryadok-i-dokumenty

date: 2026-12-03
score_total: 86/100
core_eeat_lite: 18/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×6+, FAQ 7, таблицы, ol, blockquote workflow |
| GEO / citability | 25 | 24 | TL;DR ППС/СИП, таблица 1398, L43/L04/L110 hub |
| CORE-EEAT lite | 15 | 15 | 18/20 (см. ниже) |
| Human voice | 15 | 13 | 0 slop; −2 over-long (2) |
| Fact safety | 15 | 12 | fact-check PASS (11 stats, 2 verified bank) |
| Contract HTML | 10 | 8 | linter PASS, ~8.5k ✓; −2 cover pending |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 18/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | H1/title — оспаривание патента, ст. 1398 |
| C02 | ✓ | Lead + TL;DR answer-first |
| C03 | ✓ | Конкурент, ответчик с слабым патентом |
| C04 | ✓ | ППС, 1398, уровень техники, 1.27.3, СИП |
| O01 | ✓ | H2 = research outline |
| O02 | ✓ | ППС vs СИП → основания → УТ → возражение → коллегия → СИП |
| O03 | ✓ | FAQ 7 |
| O04 | ✓ | таблица, ol, blockquote |
| R01 | ✓ | Standalone блоки |
| R02 | ✓ | consultant, patent-family ППС, ipc СИП |
| R03 | ✓ | 7k/5k пошлины — таблица LAW_487430 |
| R04 | ✓ | FAQ answer-first |
| E01 | ✓ | Отстройка от L43 (заявка) и L110 (претензия) |
| E02 | ✓ | «Делайте / не делайте» в секциях |
| E03 | ✓ | CTA `/patent`, L100 реестр |
| Exp01 | ✓ | Режим B |
| Exp02 | ✓ | research-notes |
| Exp03 | ✓ | 0 slop |
| Ept01 | ✓ | Не юрконсультация, исход коллегии не гарантирован |
| Ept02 | ✓ | L43, L04, L109, L110, L100 |

## Script reports

| Скрипт | Verdict | Файл |
|--------|---------|------|
| fact-check | PASS | fact-check-report.json |
| link-verify | PASS | link-verify.json |
| html-linter | PASS | html-linter-report.json |
| slop-detector | PASS | slop-detector-report.json |
| cannibalization | WARNING (repo-wide) | cannibalization-report.json |
| utility gate | PASS (WARN title_seo) | utility-gate-report.json |
| lireate privacy | PASS | (`--all-lireate`) |

## Link verify

- total: 15, failed: 0
- site-base: `LIREATE_PUBLIC_SITE_URL`, `--timeout 45`
- fix cycle: `fips.ru/registers-web` → searchplatform; fips Правила ППС (403) → patent-family; `rospatent.gov.ru/dues` (SSL) → consultant 487430; L04 → live slug `otkazali_v_vyidache…`; L110 → `canonical_path`

## GEO QA fixes applied

1. Внешние ссылки на реестр и пошлины — рабочие HTTP 200.
2. Хаб-ссылки на L04/L110 по live/repo canonical.
3. Дубль searchplatform в списке УТ убран (одна ссылка в H2).

## Gate

**PASS** — директор может запускать cover || schema.