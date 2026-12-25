# Excalibur BLOG — Cloud Automation Setup

> **Статьи блога lireate.ru:** главные правила выбора темы, текста, мета, ссылок, фактов и публикации собраны в [docs/ARTICLE_GUIDE.md](docs/ARTICLE_GUIDE.md). Если этот файл расходится с регламентом, для статей lireate.ru действует регламент.

> ## ⛔ Lireate: правило очереди тем (обязательно, приоритет над всем ниже)
> 1. Первым шагом: `python3 scripts/excalibur_blog_today.py` (или `python3 scripts/lireate_topic_queue.py`).
> 2. Тема = первая карточка `## Lxx` в `memory/topics/blog-topics.md` со `status: new`, у которой **нет** папки `memory/blog/articles/Lxx-*`.
> 3. Если скрипт печатает `NO_NEW_TOPIC` — **стоп**: не писать статью, не обновлять старую, не создавать ветку/PR. В ответе только `NO_NEW_TOPIC`.
> 4. **Никогда не переписывать существующую статью** (L01 и любые папки в `memory/blog/articles/`). `LIREATE_TOPIC_ID`/`EXCALIBUR_TOPIC_ID`, указывающий на существующую папку, игнорируется.
> 5. После написания статьи поставить в её карточке `status: written` (в том же PR). `published` ставит **CRON на хостинге** после успешного INSERT.
> 6. Публикация на хостинге: `lireate_hosting_publish.py` без `--article-dir` берёт только самую новую неопубликованную папку L*; если нет — `NO_NEW_ARTICLE`, exit 0, без `--update`.
> 7. **Auto-merge PR:** после PASS (lint, SEO, GEO QA, **collage-v1** `lireate_collage_pipeline.py`, `lireate_collage_publish_gate.py` для L07+) — merge при зелёном CI. `COVER_BLOCKER` → не мержить. KIE только legacy L01–L06.
> 8. Live после merge — только **CRON** на REG.RU, не ручное одобрение владельца.


Настройка запуска в **Cursor Cloud Agents / Automations** по образцу [kovcheg-office-cloud](https://github.com/Horosheff/kovcheg-office-cloud).

## Что запускаем

Пайплайн одной статьи:

```text
today + research_start → research → writer → geo-qa → cover||schema → indexer → publish?
```

## Структура репозитория (как у Kovcheg Cloud)

```text
<PROJECT_ROOT>/
  AGENTS.md                          ← инструкции Cloud Agent
  CLOUD-AUTOMATION.md                ← этот файл
  .env.example
  .cursor/
    agents/                          ← Task types для Cloud
    skills/
    rules/
    excalibur-blog-handoff.md        ← runtime, не в git
    excalibur-blog-fragments/        ← cover + schema parallel
  agents/                            ← исходники плагина
  skills/
  shared/
  scripts/
  memory/
  .cursor-plugin/plugin.json
```

## Cursor docs

- [Cloud Agents setup](https://cursor.com/docs/cloud-agent/setup.md)
- [Secrets / env vars](https://cursor.com/docs/cloud-agent/setup.md#environment-variables-and-secrets)
- [Automations](https://cursor.com/docs/cloud-agent/automations.md)
- [Self-hosted pool](https://cursor.com/docs/cloud-agent/self-hosted-pool.md)
- [MCP in Cloud](https://cursor.com/docs/cloud-agent/capabilities.md#mcp-tools)

## Self-hosted worker

Нужен, если в облаке Cursor нет:

- MCP KV (`gpt-image-2` для обложек);
- FTP к WordPress;
- стабильного web search для research.

```powershell
cd "<PROJECT_ROOT>"
$env:CURSOR_API_KEY="YOUR_KEY"
$env:EXCALIBUR_PROJECT_ROOT="<PROJECT_ROOT>"
agent worker start --pool --pool-name excalibur-blog --idle-release-timeout 600
```

## Secrets / env vars (lireate-news / REG.RU)

Из `.env.example` + Cloud Dashboard. Для **этого репо** важны только **LIREATE_*** (`FTP_*` / `SFTP_*` в Secrets могут остаться для других проектов).

| Variable | Зачем |
|----------|-------|
| `LIREATE_SFTP_HOST` / `PORT` / `USER` / `PASSWORD` | FTP REG.RU (хост и порт из панели) |
| `LIREATE_REMOTE_SITE_ROOT` | каталог на FTP после login |
| `LIREATE_PUBLIC_SITE_URL` | публичный URL сайта |
| `LIREATE_ALLOW_PUBLISH` | `yes` когда готовы выкладывать |
| `LIREATE_ADMIN_URL` / `LIREATE_ADMIN_USER` / `LIREATE_ADMIN_PASSWORD` | вход в CMS для создания новости (см. autopublish doc) |
| `EXCALIBUR_PROJECT_ROOT` | корень репо на worker |
| `KIE_API_KEY` | legacy L01–L06 only (`scripts/lireate_cover_kie.py`; **L07+** → `lireate_collage_pipeline.py`, без KIE) |

Проверка FTP (legacy): `python3 scripts/lireate_reg_ru_check.py` — см. `shared/lireate-reg-ru-connection.md`.  
**Каноническая автоматизация Lireate NEWS:** `LIREATE-AUTOMATION.md` (Cloud контент + REG.RU hosting publish).  
Установка на сервере: `docs/lireate-autopub-hosting.ru.md`.

Не коммитить: `memory/site.env.local`, реальные ключи MCP.

## Automation schedule

Cursor Automation → Schedule, пример:

```text
0 10,15,20 * * *
```

- Repository: ваш fork `excalibur-blog` / EXCALIBUR
- Worker pool: `excalibur-blog`
- Branch: `main`

## Automation prompt (шаблон)

```text
Ты работаешь в репозитории Excalibur BLOG.

Запусти полный пайплайн SEO/GEO статьи через оркестратора (Директор), не выполняя роли сам.

0. Прочитай AGENTS.md и shared/agent-pipeline-pitfalls.md.
1. python3 scripts/excalibur_blog_today.py — зафиксируй дату и topic_id.
2. Сбрось .cursor/excalibur-blog-handoff.md одной строкой "# Excalibur BLOG — новая сессия".
3. Очисти .cursor/excalibur-blog-fragments/.
4. python3 scripts/excalibur_blog_research_start.py --topic-id <из EXCALIBUR_SUGGESTED_TOPIC_ID или env>.
5. Task(excalibur-blog-research) → research-notes.md.
6. Task(excalibur-blog-writer) → article.html + meta.
7. Task(excalibur-blog-geo-qa) → PASS + все QA JSON.
8. ПАРАЛЛЕЛЬНО Task(excalibur-blog-cover) + Task(excalibur-blog-schema).
   Cover/schema пишут во fragments; перенеси в handoff.
9. Task(excalibur-blog-indexer).
10. Task(excalibur-blog-publish) — **автоматически** после Indexer (skip только publish:no). Skill: publish-excalibur-blog. Обнови shared/published-articles.md.

Fallback: если Task types недоступны — generalPurpose per role (см. AGENTS.md).

Запрещено: single-agent pipeline, cover до QA PASS, секреты в handoff.

Финальный ответ: article_dir + QA verdict + publish URL или блокер.
```

## После каждого прогона

Проверь изменения:

- `shared/published-articles.md` (если publish)
- `memory/blog/excalibur-blog-run-log.md`
- артефакты в `memory/blog/articles/<topic_id>-<slug>/`

**Lireate:** после зелёного CI агент **сам мержит** PR статьи в `main` (см. AGENTS.md § auto-merge). Excalibur WP: merge PR, чтобы следующий run видел ledger.

## Локальная разработка плагина

Правки agents/skills делай в `agents/` и `skills/`, затем **синхронизируй в `.cursor/`**:

```powershell
Copy-Item agents\* .cursor\agents\ -Force
Copy-Item skills\* .cursor\skills\ -Recurse -Force
Copy-Item rules\* .cursor\rules\ -Force
```

Или добавь script `scripts/sync_cursor_cloud.ps1` при необходимости.
