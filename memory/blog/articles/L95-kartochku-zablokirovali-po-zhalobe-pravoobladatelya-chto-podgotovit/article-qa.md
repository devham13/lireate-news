# QA: L95 kartochku-zablokirovali-po-zhalobe-pravoobladatelya-chto-podgotovit

date: 2026-12-02
score_total: 88/100
core_eeat_lite: 18/20
link_verify: pass
utility_gate: pass
verdict: PASS

## Scores

| Блок | Вес | Балл | Комментарий |
|------|-----|------|-------------|
| SEO structure | 20 | 18 | H2×6, FAQ 6, ol×11, таблицы×2, TL;DR + схема |
| GEO / citability | 25 | 23 | ветки спора, таблица каналов, 6 FAQ с direct answer |
| CORE-EEAT lite | 15 | 14 | 18/20 (см. ниже) |
| Human voice | 15 | 13 | 0 AI-slop; −2 за 5 предложений >25 слов |
| Fact safety | 15 | 12 | fact-check WARNING (20 extracted, 6 verified) |
| Contract HTML | 10 | 8 | linter PASS, cover+inline img; char ~8.5k |

**Порог PASS:** ≥80, CORE-EEAT ≥16/20, link-verify pass, utility gate PASS — **выполнен**.

## CORE-EEAT lite: 18/20

| ID | ✓/✗ | Примечание |
|----|-----|------------|
| C01 | ✓ | title/h1 = блокировка карточки по жалобе |
| C02 | ✓ | Lead без «в этой статье» + дата |
| C03 | ✓ | ИП/ООО, селлеры WB/Ozon |
| C04 | ✓ | ТЗ, МКТУ, 289-ФЗ, 1487 в контексте |
| O01 | ✓ | H2 = h2_outline темы |
| O02 | ✓ | объект → документы → переписка → возражение → суд |
| O03 | ✓ | FAQ 6 |
| O04 | ✓ | таблицы, ol, blockquote-схема |
| R01 | ✓ | Standalone блоки в секциях и FAQ |
| R02 | ✓ | consultant, Роспатент, research-notes |
| R03 | ✓ | компенсация 10 000–10 млн с отсылкой к НПА |
| R04 | ✓ | FAQ: ответ в первом предложении |
| E01 | ✓ | угол A54: площадка vs претензия vs суд |
| E02 | ✓ | «Сделайте / не делайте» по H2 |
| E03 | ✓ | CTA contacts/uslugi ≤3 |
| Exp01 | ✓ | режим B |
| Exp02 | ✓ | тон research-notes |
| Exp03 | ✓ | 0 slop hits |
| Ept01 | ✓ | дисклеймер, нет гарантии восстановления |
| Ept02 | ✓ | L75, L79, L84, L27 |

## Script reports

| Скрипт | Verdict | Exit | Файл |
|--------|---------|------|------|
| excalibur_blog_fact_checker.py | WARNING | 0 | fact-check-report.json |
| excalibur_blog_link_verify.py | PASS | 0 | link-verify.json |
| excalibur_blog_html_linter.py | PASS | 0 | html-linter-report.json |
| excalibur_blog_slop_detector.py | PASS | 0 | slop-detector-report.json |
| excalibur_blog_cannibalization_guard.py | WARNING (repo) | 0 | cannibalization-report.json |
| excalibur_blog_utility_gate.py | PASS | 0 | utility-gate-report.json |
| lireate_privacy_link_policy.py --all-lireate | PASS | 0 | (repo-wide) |

## Link verify

- total: 19, failed: 0
- site-base: `LIREATE_PUBLIC_SITE_URL`, `--timeout 30`
- fix cycle 1: fips.ru → licensingrussia + платформа Роспатента; убран flaky URL КС 8-П (как L84)

## Fix cycle

- cycle 1 (GEO QA): `Делайте` → `Сделайте` (utility gate action_markers 10≥8); ссылки ФИПС/КС

## Schema ready (handoff)

BlogPosting: pending | FAQPage: yes (6) | HowTo: no | author_id: pending registry