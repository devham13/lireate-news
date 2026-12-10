# Research notes — L127 «Регистрация программы для ЭВМ в Роспатенте: документы, пошлина и сроки»

**topic_id:** L127 (кластер **A137**)  
**site:** lireate (`lireate_category_id=19`, «Программа ЭВМ»)  
**slug:** `registraciya-programmy-dlya-evm-v-rospatente-dokumenty-poshlina-i-sroki`  
**lireate_seo_url:** `registraciya_programmyi_dlya_evm_v_rospatente_dokumentyi_poshlina_i_sroki`  
**article_mode:** B (`how_to`)  
**h1 (фикс.):** Регистрация программы для ЭВМ в Роспатенте: документы, пошлина и сроки  
**primary_query (статья / SEO):** регистрация программы для эвм в роспатенте  
**primary_query (карточка):** как зарегистрировать программу для эвм в роспатенте  
**target_service:** registraciya_programm_evm  
**research_date:** 2026-12-10  
**disclaimer:** Нормы ГК РФ (ч. 4), НК РФ, приказ Минэкономразвития № 211, регламент госуслуги на rospatent.gov.ru сверены на 10.12.2026. Материал не заменяет индивидуальную юридическую консультацию.

**Utility gate (скрипт):** `python3 scripts/excalibur_blog_utility_gate.py --topic-id L127` → **PASS**.

**research-serp.json:** все запросы `result_count: 0` → SERP собран через **WebSearch** (декабрь 2026).

**fact-bank.md:** прямых строк по регистрации ПО нет; опираемся на официальные НПА и страницу госуслуги (см. таблицу фактов).

---

## Яндекс Вордстат

**⚠️ WORDSTAT AUTH WARNING:** namespace `user-mcp-kv` (инструмент `wordstat_get_top_requests`) в среде Cloud Agent **не подключён**. Точные показы в месяц **не получены**; объёмы спроса в текст статьи **не включать**.

При появлении MCP: <https://oauth.yandex.ru/authorize?response_type=token&client_id=c654b948515a4a07a4c89648a0831d40>

**Экспертная семантика (без объёмов, для writer):**

| Фраза | Роль |
|-------|------|
| регистрация программы для эвм в роспатенте | primary (в тексте / title) |
| как зарегистрировать программу для эвм в роспатенте | primary (карточка) |
| регистрация программного обеспечения в роспатенте | secondary |
| свидетельство на программу для эвм | secondary |
| госпошлина за регистрацию программы для эвм | secondary |
| документы для регистрации программы для эвм | secondary |
| депонируемые материалы программа для эвм | LSI |
| реферат программа для эвм 900 знаков | LSI |
| срок регистрации программы для эвм 62 рабочих дня | LSI |
| подать заявку фипс личный кабинет | LSI |
| ст 333.30 нк рф пошлина 5000 | LSI |
| добровольная регистрация ст 1262 | LSI |

---

## 1. SERP-обзор (WebSearch, декабрь 2026)

**Паттерн выдачи:** в ТОПе — **официальная госуслуга** [rospatent.gov.ru](https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov), **сервис подачи ФИПС** [new.fips.ru/podacha-zayavki/...](https://new.fips.ru/podacha-zayavki/podacha-zayavki-na-registratsiyu-programmy-dlya-evm-ili-bazy-dannykh/), **инструкции бюро** ([inilaw.com](https://inilaw.com/blog/programmnoe-obespechenie-i-evm/registraciya-programmy-dlya-evm/), [podpisal.ru](https://podpisal.ru/articles/registraciya-programmy-dlya-evm/)) и **лонгриды Habr** ([740696](https://habr.com/ru/articles/740696/), [1046135](https://habr.com/ru/articles/1046135/), [749748](https://habr.com/ru/articles/749748/)). Часто смешивают **регистрацию ПО** (формальная проверка) с **патентом на изобретение**; встречаются устаревшие «~2 месяца» без ссылки на АР № 210 и **заниженные сроки** («5 дней» — путаница с подэтапом приёма заявки).

**Пробел Lireate (A137):** единый **пошаговый маршрут** «права → пакет → пошлина → подача → сроки → результат» на **любом** десктопном/SaaS/мобильном коде (без ухода в сравнение с ТЗ и без гайда по реестру), с опорой на **ст. 1261–1262**, **п. 1 ст. 333.30 НК РФ** и актуальную страницу услуги.

| # | URL | Тип | Сильные стороны | Слабые / пробелы | Не копировать |
|---|-----|-----|-----------------|------------------|---------------|
| 1 | [rospatent.gov.ru — госуслуга](https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov) | Официальный регламент | Перечень документов, 5 000 ₽, 62 р.д., этапы | Сложная навигация | Дословную структуру НПА |
| 2 | [new.fips.ru — электронная подача](https://new.fips.ru/podacha-zayavki/podacha-zayavki-na-registratsiyu-programmy-dlya-evm-ili-bazy-dannykh/) | Сервис | Личный кабинет, 24/7 | Нужна настройка ЭП | Обещания «за пару дней» |
| 3 | [podpisal.ru — порядок 2026](https://podpisal.ru/articles/registraciya-programmy-dlya-evm/) | Гайд | Разбор 62 дней, 389-ФЗ по пошлине | Коммерческий тон | Цены услуг бюро как норма |
| 4 | [podpisal.ru — пошлина](https://podpisal.ru/articles/gosposhlina-za-registraciyu-programmy-dlya-evm/) | Гайд | ст. 333.30, единая ставка с 2025 | — | Выдуманные льготы |
| 5 | [inilaw.com — документы](https://inilaw.com/blog/programmnoe-obespechenie-i-evm/registraciya-programmy-dlya-evm/) | Бюро | Пакет документов | «На практике быстрее» без оговорок | Сроки «от нескольких дней» без АР |
| 6 | [Habr 1046135](https://habr.com/ru/articles/1046135/) | Инструкция 2026 | Скриншоты ЛК ФИПС, реферат | Путаница сроков (5 р.д. vs 62) | Структуру 1:1 |
| 7 | [Habr 740696](https://habr.com/ru/articles/740696/) | Кейс | УКЭП для ФИПС | Старый контекст | — |
| 8 | [Консультант — ст. 1261](https://www.consultant.ru/document/cons_doc_LAW_64629/ce1359ed5b9bd99896d7a496c7887e7c223a2cbc/) | НПА | Определение ПО | — | Длинные цитаты |
| 9 | [Консультант — ст. 1262](https://www.consultant.ru/document/cons_doc_LAW_64629/d0887a7ca3da6c85fbbce19815b9b1ead5e67687/) | НПА | Добровольность, состав заявки | — | — |
| 10 | [Консультант — ст. 333.30](https://www.consultant.ru/document/cons_doc_LAW_28165/2401c8f5ae279ddb026b3249beb2198a5b59a78f/) | НПА | **5 000 ₽** п. 1 | — | — |
| 11 | [Приказ № 211, п. 26–30](https://www.consultant.ru/document/cons_doc_LAW_201372/94378eca2a396e597d77fd93061fe54b609a5c25/) | НПА | Депозит, реферат 900 знаков | — | — |
| 12 | [ФИПС — руководство PDF](https://new.fips.ru/to-applicants/software-and-databases/ruc_evm_bd.pdf) | Методичка | Поля свидетельства | PDF для deep-link | — |
| 13 | Lireate **L102** | Свой | Поиск в реестре после регистрации | Не процедура подачи | Дублировать маршрут registers-web |
| 14 | Lireate **L20** | Свой | ПО vs ТЗ для **мобилки** | Не универсальный how-to | Таблицу сравнения целиком |
| 15 | Lireate **L32** | Свой | Антиплагиат, претензия | Регистрация — лишь один блок | Чек-лист досудебки |

**Intent:** `how_to` — правообладатель (фаундер, ИП, юрлицо) хочет **оформить и подать заявку** на регистрацию конкретной программы, оплатить пошлину и понимать **официальный срок** и **эффект свидетельства**.

---

## 2. Антиканнибализация (материалы Lireate)

| Материал | Фокус | Как отстроить **L127** |
|----------|-------|------------------------|
| **L20** — регистрация **мобильного приложения** | **Сравнение** регистрации ПО и **товарного знака**, сторы, классы МКТУ 9/42/35 | L127 — **универсальная процедура** регистрации ПО в Роспатенте (десктоп, сервер, SaaS, мобильный код как объект ст. 1261); **1–2 абзаца**: «имя и иконка в сторах → см. L20» |
| **L102** — **реестр** программ для ЭВМ | **Как найти** запись, проверить свидетельство, registers-web / searchplatform | L127 — **до** появления записи: заявка, материалы, пошлина; после выдачи свидетельства — **одна ссылка** «проверить номер в реестре → L102» |
| **L32** — защита от **плагиата кода** | NDA, договоры с dev, **доказательства копирования**, претензия | L127 — регистрация как **опциональный** инструмент фиксации сведений (ст. 1262), **без** экспертизы уникальности; антиплагиат и споры → L32 |
| Услуга `/registraciya_programm_evm` | Коммерческое сопровождение | L127 даёт **самостоятельный** маршрут; CTA на услугу — после чек-листа |

**Ключевое отличие (lead / FAQ):** L127 отвечает на «**какие документы подать, сколько платить и сколько ждать**». L20 — «**что выбрать для приложения: ПО или ТЗ**». L102 — «**где смотреть уже зарегистрированную программу**». L32 — «**как защитить код от копирования и что делать при плагиате**».

---

## 3. Источники (проверено 10.12.2026)

| Ресурс | URL | Назначение |
|--------|-----|------------|
| Госуслуга Роспатента | https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov | Документы, пошлина, сроки, способы подачи, FAQ (50 стр.) |
| Подача через ФИПС | https://new.fips.ru/podacha-zayavki/podacha-zayavki-na-registratsiyu-programmy-dlya-evm-ili-bazy-dannykh/ | Электронная подача, Личный кабинет |
| Образцы форм | https://rospatent.gov.ru/ru/docs/form/forms | Заявление, согласия (приказ № 211) |
| Ст. 1261 ГК РФ | https://www.consultant.ru/document/cons_doc_LAW_64629/ce1359ed5b9bd99896d7a496c7887e7c223a2cbc/ | Определение программы для ЭВМ |
| Ст. 1262 ГК РФ | https://www.consultant.ru/document/cons_doc_LAW_64629/d0887a7ca3da6c85fbbce19815b9b1ead5e67687/ | Добровольная регистрация, реестр |
| П. 1 ст. 333.30 НК РФ | https://www.consultant.ru/document/cons_doc_LAW_28165/2401c8f5ae279ddb026b3249beb2198a5b59a78f/ | **5 000 ₽** за рассмотрение заявки |
| Приказ № 211 (депозит) | https://www.consultant.ru/document/cons_doc_LAW_201372/94378eca2a396e597d77fd93061fe54b609a5c25/ | Исходный текст/фрагменты, реферат |
| Руководство ФИПС | https://new.fips.ru/to-applicants/software-and-databases/ruc_evm_bd.pdf | Детали оформления |

---

## 4. Таблица фактов (только с URL)

| Факт | Источник | Дата | Можно в текст |
|------|----------|------|---------------|
| Программа для ЭВМ — совокупность данных и команд в объективной форме; охраняются исходный и объектный код, подготовительные материалы, аудиовизуальные отображения; права — как на литературное произведение (**ст. 1261 ГК РФ**) | [ст. 1261](https://www.consultant.ru/document/cons_doc_LAW_64629/ce1359ed5b9bd99896d7a496c7887e7c223a2cbc/) | ред. 04.01.2026 | да |
| С **01.01.2027** планируется уточнение понятия «программы для ЭВМ» (ФЗ № 296-ФЗ) — для L127 достаточно краткой сноски «изменения с 2027» | [примечание к ст. 1261](https://www.consultant.ru/document/cons_doc_LAW_64629/ce1359ed5b9bd99896d7a496c7887e7c223a2cbc/) | 2026 | да (кратко) |
| Исключительное право на ПО **возникает при создании**; государственная регистрация для возникновения права **не обязательна** (отсылка к общим правилам об объектах АП, **ст. 1259** и др.) | [ст. 1262 п. 1](https://www.consultant.ru/document/cons_doc_LAW_64629/d0887a7ca3da6c85fbbce19815b9b1ead5e67687/); общий контекст ГК ч.4 | 2026 | да |
| Правообладатель **по желанию** может зарегистрировать программу в Роспатенте в срок действия исключительного права (**п. 1 ст. 1262**) | [ст. 1262](https://www.consultant.ru/document/cons_doc_LAW_64629/d0887a7ca3da6c85fbbce19815b9b1ead5e67687/) | 2026 | да |
| ПО с **государственной тайной** госрегистрации **не подлежит**; заявитель несёт ответственность за разглашение (**п. 1 ст. 1262**) | [ст. 1262](https://www.consultant.ru/document/cons_doc_LAW_64629/d0887a7ca3da6c85fbbce19815b9b1ead5e67687/) | 2026 | да |
| **Одна заявка — одна программа** (или одна БД) (**п. 2 ст. 1262**) | [ст. 1262](https://www.consultant.ru/document/cons_doc_LAW_64629/d0887a7ca3da6c85fbbce19815b9b1ead5e67687/) | 2026 | да |
| Заявка включает: заявление (правообладатель, автор при отсутствии отказа), **депонируемые материалы + реферат** (**п. 2–3 ст. 1262**) | [ст. 1262](https://www.consultant.ru/document/cons_doc_LAW_64629/d0887a7ca3da6c85fbbce19815b9b1ead5e67687/) | 2026 | да |
| Проверка — **формальная** (комплектность документов и соответствие требованиям), **без** экспертизы новизны/оригинальности кода | [ст. 1262 п. 3](https://www.consultant.ru/document/cons_doc_LAW_64629/d0887a7ca3da6c85fbbce19815b9b1ead5e67687/); [госуслуга](https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov) | 2026 | да |
| При положительной проверке: запись в **Реестр программ для ЭВМ**, **свидетельство** (электронное; по желанию на бумаге), публикация в **официальном бюллетене** (**п. 3 ст. 1262**) | [ст. 1262](https://www.consultant.ru/document/cons_doc_LAW_64629/d0887a7ca3da6c85fbbce19815b9b1ead5e67687/) | 2020+ | да |
| Сведения реестра считаются **достоверными, пока не доказано иное**; ответственность за достоверность сведений несёт **заявитель** (**п. 6 ст. 1262**) | [ст. 1262](https://www.consultant.ru/document/cons_doc_LAW_64629/d0887a7ca3da6c85fbbce19815b9b1ead5e67687/) | 2026 | да |
| **Госпошлина** за рассмотрение заявки на госрегистрацию ПО/БД/топологии и решение по ней — **5 000 рублей** (**п. 1 ст. 333.30 НК РФ**, ред. ФЗ № 389-ФЗ от 23.11.2024) | [ст. 333.30 НК РФ](https://www.consultant.ru/document/cons_doc_LAW_28165/2401c8f5ae279ddb026b3249beb2198a5b59a78f/); [госуслуга](https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov) | 2026 | да (**перепроверено**) |
| Страница госуслуги дублирует ставку: пошлина за рассмотрение заявки на регистрацию ПО или БД — **5 000 рублей** | [rospatent.gov.ru](https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov) | 16.01.2025+ | да |
| За **внесение изменений** в реестр (сведения о правообладателе/авторе) — **3 000 ₽** за программу (**п. 2 ст. 333.30**) — упомянуть кратко, не путать с первичной регистрацией | [ст. 333.30](https://www.consultant.ru/document/cons_doc_LAW_28165/2401c8f5ae279ddb026b3249beb2198a5b59a78f/) | 2026 | да (вторично) |
| **Максимальный срок** услуги: регистрация и выдача свидетельства — **62 рабочих дня** с даты **приёма** заявки; может **увеличиваться** при донесении материалов, уплате/проверке пошлины | [госуслуга](https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov) | 2026 | да |
| Подэтапы (макс.): приём заявки — **5** р.д.; проверка пошлины — **10** р.д.; проверка соответствия — **40** р.д.; внесение в реестр — **2** р.д.; выдача свидетельства — **5** р.д.; публикация в бюллетене — до **25** р.д. с положительного решения | [госуслуга, схема АР](https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov) | 2026 | да |
| К заявке (помимо заявления и депозита): согласие на **обработку ПДн**, согласие **автора** на упоминание, **доверенность** представителя при необходимости; подтверждение уплаты пошлины — **по инициативе** заявителя | [госуслуга](https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov) | 2026 | да |
| Депонируемые материалы: **полный или фрагменты** исходного текста (или иная форма языка) в объёме, **достаточном для идентификации**; допускаются подготовительные материалы и аудиовизуальные отображения (**п. 27 приказа № 211**) | [приказ № 211](https://www.consultant.ru/document/cons_doc_LAW_201372/94378eca2a396e597d77fd93061fe54b609a5c25/) | 2016+ | да |
| **Реферат** — до **900 знаков**: назначение, функции, язык, объём в байтах; для публикации в бюллетене (**п. 30 приказа № 211**) | [приказ № 211](https://www.consultant.ru/document/cons_doc_LAW_201372/94378eca2a396e597d77fd93061fe54b609a5c25/) | 2016+ | да |
| На бумажной подаче код (кроме реферата) — **PDF/A** на машиночитаемом носителе; титульный лист с названием, правообладателем и авторами (**п. 29 приказа № 211**) | [приказ № 211](https://www.consultant.ru/document/cons_doc_LAW_201372/94378eca2a396e597d77fd93061fe54b609a5c25/) | 2016+ | да |
| FAQ Роспатента: объём депозита не ограничен правилами, но экспертная проверка ориентирована примерно на **50 страниц** идентифицирующих материалов | [госуслуга, FAQ](https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov) | 2026 | да |
| Подача: **окно приёма** (Москва, Бережковская наб., 30, корп. 1), **почта**, **сайт Роспатента**, **Госуслуги**; электронная — через **ФИПС** / ЕПГУ | [госуслуга](https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov); [ФИПС](https://new.fips.ru/podacha-zayavki/podacha-zayavki-na-registratsiyu-programmy-dlya-evm-ili-bazy-dannykh/) | 2026 | да |
| Льготы по госпошлине (обучающиеся, инвалиды, участники СВО и др.) — по **ст. 333.35 НК РФ** и памятке на странице услуги | [госуслуга](https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov) | 2026 | да (без выдуманных категорий) |
| Регистрация ПО **не заменяет** патент на изобретение и **не проверяет** патентоспособность алгоритма | [Habr 1046135](https://habr.com/ru/articles/1046135/) (пояснение); контекст ст. 1262 | 2026 | да |

---

## 5. action_outline (writer)

1. **Проверить правообладателя:** договоры с авторами/подрядчиками, что подаёт именно правообладатель (отсылка к L115 при споре заказчик–разработчик — одной строкой).
2. **Собрать реквизиты программы:** название, год создания/обнародования, авторы (или отказ от указания), правообладатель (ФЛ/ИП/ЮЛ).
3. **Подготовить депозит:** титульный лист + исходный текст **полностью или фрагменты**, достаточные для идентификации; учесть лимит ~**50 страниц** на проверку; не класть государственную тайну.
4. **Написать реферат** (≤ **900** знаков): назначение, функции, язык, объём в байтах.
5. **Оформить согласия** (ПДн, авторы), доверенность при представителе; формы — [rospatent.gov.ru/ru/docs/form/forms](https://rospatent.gov.ru/ru/docs/form/forms).
6. **Уплатить 5 000 ₽** по **п. 1 ст. 333.30 НК РФ** (реквизиты и памятка — на странице госуслуги); сохранить платёжку.
7. **Подать заявку:** предпочтительно **Личный кабинет ФИПС** / ЕПГУ / бумага; для электронной подачи обычно нужна **УКЭП** (см. инструкции ФИПС; не обещать «без ЭП» без оговорки канала).
8. **Отслеживать статус** (62 р.д. максимум; срок **не включает** время на донесение пошлины/материалов по запросу).
9. **Получить свидетельство** и номер реестра; **проверить запись** по инструкции **L102**.

**reader_outcome:** Читатель самостоятельно собирает пакет, платит **5 000 ₽**, подаёт заявку в Роспатент одним из официальных каналов, понимает **62 рабочих дня** как верхнюю планку и знает, **что даёт и чего не даёт** регистрация (без путаницы с ТЗ, реестром и антиплагиатом).

**utility_verdict:** **PASS**

---

## 6. FAQ (из карточки + research)

| Вопрос | Краткий ориентир для ответа |
|--------|----------------------------|
| Как зарегистрировать программу для ЭВМ в Роспатенте? | Заявление + депозит + реферат + согласия → пошлина 5 000 ₽ → подача ФИПС/Госуслуги/бумага → формальная проверка → свидетельство. |
| Сколько стоит регистрация программы? | **5 000 ₽** по **п. 1 ст. 333.30 НК РФ** (единая ставка для ФЛ и ЮЛ с ред. 389-ФЗ). |
| Сколько ждать? | До **62 рабочих дней** с приёма заявки; дольше при запросах материалов/пошлины. |
| Что даёт свидетельство? | Запись в реестре, официальная фиксация сведений на дату; **п. 6 ст. 1262** — презумпция достоверности сведений реестра; **не** гарантия «уникальности» кода. |
| Обязательна ли регистрация? | **Нет**, добровольная (**ст. 1262**); право возникает при создании. |
| Можно ли зарегистрировать только мобильное приложение? | Да, как ПО; для **имени/иконки в сторах** см. **L20**. |
| Где проверить после регистрации? | **L102** — реестр на registers-web / searchplatform. |

---

## 7. h2_outline (из карточки L127)

1. Программа для ЭВМ как объект АП (**ст. 1261**)
2. Добровольная госрегистрация (**ст. 1262**)
3. Состав заявки и депонируемые материалы (приказ № 211)
4. Пошлина **5 000 ₽** (**ст. 333.30 НК РФ**)
5. Сроки и свидетельство (62 р.д., подэтапы)
6. Что даёт регистрация (и чего не даёт) + ссылки **L20**, **L102**, **L32**

---

## 8. Риски для writer

- Не путать **5 рабочих дней** (приём заявки) с **62 рабочими днями** (вся услуга).
- Не обещать регистрацию «за 2–5 дней» как норму — только как частный опыт бюро **с оговоркой**, что законный максимум — 62 р.д.
- **Пошлина 5 000 ₽** — только **п. 1 ст. 333.30** для **первичной** заявки; не смешивать с 3 000 ₽ за изменения в реестре.
- Не утверждать, что регистрация **блокирует** плагиат или **заменяет** ТЗ / договоры с разработчиками.
- Регистрация **БД** — тот же регламент услуги, но **L127** фокус на ПО; БД — одной фразой «отдельный объект, та же процедура».
- Ссылки на политику ПДн lireate — только канон из `shared/lireate-legal-page-urls.md`.
- CTA: `registraciya_programm_evm` — после практического блока.
- Среднее тире «–»; без эмодзи.

---

## 9. Готовность к writer

| Критерий | Статус |
|----------|--------|
| SERP ≥ 3 конкурента | ✅ (WebSearch) |
| Факты с URL (≥15) | ✅ (26) |
| Антиканнибализация L20 / L102 / L32 | ✅ |
| Пошлина 5 000 ₽ перепроверена | ✅ (НК + rospatent) |
| h2_outline из карточки | ✅ |
| action_outline | ✅ (9 шагов) |
| reader_outcome + utility_verdict | ✅ PASS |
| FAQ | ✅ |
| Wordstat | ⚠️ MCP недоступен |
| Utility gate | ✅ L127 |

**Writer:** этот файл, `research-context.json`, карточка **L127** в `memory/topics/blog-topics.md`.

---

=== EXCALIBUR BLOG RESEARCH ===

**topic_id:** L127  
**article_dir:** `memory/blog/articles/L127-registraciya-programmy-dlya-evm-v-rospatente-dokumenty-poshlina-i-sroki/`  
**research_notes:** `memory/blog/articles/L127-registraciya-programmy-dlya-evm-v-rospatente-dokumenty-poshlina-i-sroki/research-notes.md`  
**cluster:** A137  
**utility_verdict:** PASS  
**reader_outcome:** Собрать и подать заявку на регистрацию программы для ЭВМ, уплатить 5 000 ₽, ориентироваться на срок до 62 рабочих дней и понять эффект свидетельства без дублирования L20/L102/L32.  
**blockers:** Wordstat MCP (`user-mcp-kv`) недоступен — без показов в месяц.  
**next:** excalibur-blog-writer