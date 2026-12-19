# Research notes: реестр Минцифры vs Роспатент

**topic_id:** L159  
**date:** 19.12.2026  
**utility_verdict:** PASS

## Reader outcome

Читатель за 20 минут разведёт **реестр отечественного ПО** Минцифры и **госрегистрацию программы в Роспатенте**, выберет нужный маршрут (один из институтов или оба) и соберёт чеклист документов без ожидания налоговых льгот от свидетельства Роспатента.

## Action outline

1. Зафиксировать цель: защита кода в споре, НДС/закупки, учёт НМА или демонстрация для инвестора.
2. Проверить цепочку прав на код (договоры с разработчиками, отчуждение, служебное задание).
3. При необходимости доказательства авторства - подготовить депозит и реферат для Роспатента по ст. 1262 ГК РФ.
4. При необходимости льгот - сверить правообладателя и продукт с ч. 5 ст. 12.1 149-ФЗ и ПП РФ № 1236.
5. Собрать доказательства российского происхождения: доля иностранных выплат, локация кода, поддержка в РФ.
6. Подать заявление на **reestr.digital.gov.ru** с УКЭП (если выбран реестр).
7. Заложить сопровождение: ежегодное подтверждение сведений в реестре (не позднее 1 июня).
8. При обоих маршрутах - синхронизировать наименование, версию и правообладателя в карточках.
9. При сомнении - запросить сопровождение на `/registraciya_programm_evm/`.

## SERP (WebSearch, 19.12.2026)

| Источник | Угол | Пробел для Lireate |
|----------|------|-------------------|
| rospatent.gov.ru (госуслуга) | Регламент, пошлина 5000 ₽, 62 р.д. | Мало сравнения с реестром |
| zhelezno.com | Таблица институтов | Нет пошагового выбора 2026 |
| 1-tm.ru | Льготы и путаница | Длинный коммерческий текст |
| nexoralegal.ru / gramotaib.ru | ПП 1236, документы | Мало связки с депозитом кода |
| reestr.digital.gov.ru | Портал подачи | Нужен практический workflow |

## Wordstat

⚠️ WORDSTAT AUTH WARNING: инструмент `wordstat_get_top_requests` (user-mcp-kv) в среде агента недоступен. Точные объёмы спроса не получены. Семантика опирается на карточку темы и SERP.

Ожидаемые кластеры (экспертная оценка): «реестр отечественного по», «включение в реестр российского программного обеспечения», «свидетельство роспатента на программу», «реестр российского по минцифры», «как выбрать реестр или роспатент».

## Fact table

| Утверждение | Источник | Дата проверки |
|-------------|----------|----------------|
| Регистрация программы для ЭВМ в Роспатенте добровольная; выдаётся свидетельство | [ст. 1262 ГК РФ](https://www.consultant.ru/document/cons_doc_LAW_64629/d0887a7ca3da6c85fbbce19815b9b1ead5e67687/) | 19.12.2026 |
| Переход исключительного права на зарегистрированную программу и залог подлежат госрегистрации в Роспатенте | [п. 5 ст. 1262 ГК РФ](https://www.consultant.ru/document/cons_doc_LAW_64629/d0887a7ca3da6c85fbbce19815b9b1ead5e67687/) | 19.12.2026 |
| Пошлина за регистрацию программы для ЭВМ - 5000 ₽ | [госуслуга Роспатента](https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov) | 19.12.2026 |
| Срок регистрации программы - до 62 рабочих дней с приёма заявки | [госуслуга Роспатента](https://rospatent.gov.ru/ru/stateservices/gosudarstvennaya-registraciya-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-i-vydacha-svidetelstv-o-gosudarstvennoy-registracii-programmy-dlya-elektronnyh-vychislitelnyh-mashin-ili-bazy-dannyh-ih-dublikatov) | 19.12.2026 |
| Единый реестр российских программ ведётся по 149-ФЗ (ст. 12.1) и ПП РФ № 1236 | [149-ФЗ](https://www.consultant.ru/document/cons_doc_LAW_61798/); [ПП № 1236](http://www.consultant.ru/document/cons_doc_LAW_188734/) | 19.12.2026 |
| Заявление в реестр подаётся через официальный портал оператора | [reestr.digital.gov.ru](https://reestr.digital.gov.ru/) | 19.12.2026 |
| Выплаты иностранным лицам по договорам на разработку/лицензирование ПО - менее 30% выручки от программы (типичное условие для коммерческого ПО по Правилам) | [обзор Nexora Legal](https://nexoralegal.ru/media/russian-software-registry/) + сверка с ПП 1236 | 19.12.2026 |
| Свидетельство Роспатента не заменяет включение в реестр для НДС-льготы на право использования ПО из реестра | [1-tm.ru](https://1-tm.ru/blog/reestr-otechestvennogo-po-minczifry-kakie-lgoty-dayot-i-pochemu-svidetelstvo-rospatenta-eto-drugoe) + [НК РФ ст. 149](https://www.consultant.ru/document/cons_doc_LAW_28165/) | 19.12.2026 |
| Экспертиза Роспатента по ПО - формальная (комплектность), без оценки уникальности кода | [zhelezno.com](https://zhelezno.com/zashchita-po/registracija-po-v-rospatente-i-mincifry-raznye-celi-i-dokumenty) | 19.12.2026 |
| Правила № 1236 в редакции ПП РФ № 1937 действуют с 1 марта 2026 (совместимость с доверенными ОС поэтапно) | [nevskylaw.ru](https://nevskylaw.ru/knowledge/registraciya-po-v-reestre-mincifry-vnesenie-v-2025-godu/) | 19.12.2026 |

## Competitor gaps

- Редко дают единую таблицу «вопрос - Роспатент - Минцифры».
- Мало workflow «сначала цель, потом институт».
- Путаница НДС и закупок со «свидетельством как универсальным документом».

## Internal links

- `/reestr_programm_dlya_evm_rospatenta_kak_nayti_zapis_i_proverit_svidetelstvo/` - поиск записи Роспатента
- `/registraciya_programmyi_dlya_evm_v_rospatente_dokumentyi_poshlina_i_sroki/` - пошаговая подача в Роспатент
- `/registraciya_programm_evm/` - CTA услуги

=== EXCALIBUR BLOG RESEARCH ===