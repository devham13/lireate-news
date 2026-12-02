# Research notes — L100 «Сайт с патентами: где искать патенты РФ и как открыть нужный документ»

**topic_id:** L100  
**site:** lireate (`lireate_category_id=20`, Патент)  
**slug:** `sayt-s-patentami-gde-iskat-patentyi-rf-i-kak-otkryit-nuzhnyy-dokument`  
**article_mode:** B  
**search_intent:** how_to  
**research_date:** 02.12.2026  

---

## Яндекс Wordstat

**⚠️ WORDSTAT AUTH WARNING:** MCP недоступен.

| Фраза | Роль |
|-------|------|
| сайт с патентами | primary_query |
| поиск патентов роспатент | secondary |
| патентная база фипс | secondary |
| проверить патент роспатент | secondary |
| реестр изобретений номер | LSI |
| полезная модель реестр | LSI |

---

## 1. SERP (WebSearch, 02.12.2026)

| # | URL | Роль |
|---|-----|------|
| 1 | [searchplatform.rospatent.gov.ru/patents](https://searchplatform.rospatent.gov.ru/patents) | Изобретения и ПМ: смысл, МПК, полнотекст |
| 2 | [fips.ru/registers-web](https://fips.ru/registers-web/) | Официальная карточка **по номеру** |
| 3 | [fips.ru/elektronnye-servisy](https://www.fips.ru/elektronnye-servisy/index.php) | Сводка сервисов |
| 4 | [Путеводитель ФИПС 01.11.2025](https://www.fips.ru/upload/medialibrary/Doc_Content/2/putevoditel2025.pdf) | Разводка ИЗ/ПМ/ПО |
| 5 | [ГАРАНТ — виды объектов](https://www.garant.ru/consult/civil_law/1830538/) | Ссылка на /patents и registers-web |

`research-serp.json`: DDG пуст → WebSearch.

---

## 2. Антиканнибализация

| Материал | L100 |
|----------|------|
| **L05** | Патент vs ноу-хау — не дублировать |
| **L34 / L43 / L51** | Специализированные ветки (отказ, споры) — отсылки |

---

## 3. Таблица фактов

| Факт | Источник | В текст |
|------|----------|---------|
| Объекты патентного права РФ: **изобретение**, **полезная модель**, **промышленный образец** (п. 1 ст. 1225 ГК) | [ГАРАНТ](https://www.garant.ru/consult/civil_law/1830538/) | да |
| **Поисковая платформа** — бесплатный поиск **изобретений и полезных моделей** (российские и зарубежные массивы), URL раздела патентов | [searchplatform/patents](https://searchplatform.rospatent.gov.ru/patents); [путеводитель 2025](https://www.fips.ru/upload/medialibrary/Doc_Content/2/putevoditel2025.pdf) | да |
| На платформе **по состоянию на путеводитель 01.11.2025** поиск **промышленных образцов** дорабатывался; для ПО — **открытые реестры ФИПС**, RUDE (ИПС), DesignView | [putevoditel 2025](https://www.fips.ru/upload/medialibrary/Doc_Content/2/putevoditel2025.pdf) | да* |
| **Открытые реестры**: разделы **Изобретения** (реестр + реестр заявок), **Полезные модели**, **Промышленные образцы** | [registers-web](https://fips.ru/registers-web/) | да |
| Поиск в реестре: параметр **«Номер регистрации»** / номер документа — **точное значение**; маски запрещены | [registers-web](https://fips.ru/registers-web/) | да |
| Номер патента на изобретение: 7 цифр + вид документа **C1**; полезная модель — **U1** (пример в PDF платформы `2839945 C1`) | [PDF патента](https://searchplatform.rospatent.gov.ru/media/National/RU/C1/2025/05/14/0002839945/0002839945.pdf) | да |
| **ИПС ФИПС** (платные/бесплатные БД): поиск по названию, реферату, МПК — см. [instr_search](https://fips.ru/elektronnye-servisy/informatsionno-poiskovaya-sistema/instr_search_2018.pdf) | ФИПС | да |
| **RUDE** — бесплатная БД промышленных образцов РФ с 1993 г. | [RUDE](https://www.fips.ru/elektronnye-servisy/informatsionno-poiskovaya-sistema/promyshlennye-obraztsy-rude.php) | да |
| Промышленный образец по номеру — реестр **«Промышленные образцы»** на registers-web | [elektronnye-servisy](https://www.fips.ru/elektronnye-servisy/index.php) | да |
| Официальные **бюллетени** Роспатента — [publication-web](https://new.fips.ru/publication-web/) | ФИПС | да |

\* На 02.12.2026 уточнить в writer: зайти на главную [searchplatform](https://searchplatform.rospatent.gov.ru/) — если раздел ПО появился, одной фразой обновить; иначе держать маршрут ФИПС.

---

## 4. Угол

**reader_outcome:** Отличит сайты rospatent.gov.ru, fips.ru и Поисковую платформу; откроет патент РФ по номеру в открытом реестре, найдёт аналоги по тексту на платформе и вытащит формулу/PDF.

**action_outline:**

1. Определить тип: **изобретение / ПМ / промобразец** (по коду документа или контексту).
2. Известен **номер** → [registers-web](https://fips.ru/registers-web/) → нужный реестр → параметр «Номер регистрации» → карточка + PDF.
3. Известна **тема/слово** → [searchplatform.rospatent.gov.ru/patents](https://searchplatform.rospatent.gov.ru/patents): естественный язык, МПК, похожие документы.
4. **Промобразец по образу** — RUDE/DesignView (putevoditel); по номеру — registers-web.
5. Статус действия — **цвет/строка статуса** в реестре, даты в библиографии.
6. Заявка (не патент) — реестр **заявок** соответствующего вида.
7. Сохранить PDF; для глубокого анализа — L05/L51, не путать с **товарным знаком** (L98/L99).

**utility_verdict:** PASS

## FAQ

1. Где официально смотреть патенты РФ?  
2. Чем searchplatform отличается от registers-web?  
3. Как открыть патент по номеру?  
4. Где искать полезную модель?  
5. Где промышленный образец?  
6. Платно ли искать?

=== EXCALIBUR BLOG RESEARCH ===