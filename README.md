# warehouse-robot-assignment

Тестовое задание по теме внедрения робота-сортировщика на складе e-commerce компании.

Репозиторий оформлен как небольшой demo-проект и включает:

- аналитическую часть по процессу интеграции WMS и робота;
- пример Python-скрипта для поиска зависших задач;
- SQL-запрос для выборки задач в статусе `IN_PROGRESS`, не обновлявшихся более 10 минут;
- примеры AI-промптов для рабочих сценариев.

## Repository Structure

```text
.
|-- docs/
|   `-- assignment-answer.md
|-- sql/
|   `-- find_stale_tasks.sql
|-- src/
|   `-- robot_tasks_monitor.py
|-- .gitignore
|-- README.md
`-- requirements.txt
```

## Contents

### 1. Analysis and project approach

Файл [docs/assignment-answer.md](/C:/Users/Adm/OneDrive/文档/Playground/docs/assignment-answer.md) содержит:

- описание процесса `WMS -> API -> robot -> API -> WMS`;
- сущности и статусы;
- возможные причины потери заданий;
- план ведения проекта по этапам;
- риски и зависимости;
- пример статус-апдейта заказчику;
- AI-подход и пошаговый план расследования инцидента.

### 2. Python monitoring script

Файл [src/robot_tasks_monitor.py](/C:/Users/Adm/OneDrive/文档/Playground/src/robot_tasks_monitor.py) демонстрирует:

- получение списка задач через API-клиент;
- поиск "зависших" задач;
- логирование;
- обработку ошибок API;
- работу с моковым источником данных без реального API.

### 3. SQL query

Файл [sql/find_stale_tasks.sql](/C:/Users/Adm/OneDrive/文档/Playground/sql/find_stale_tasks.sql) содержит SQL-запрос для поиска задач в статусе `IN_PROGRESS`, не обновлявшихся более 10 минут.

## How To Run

1. Убедиться, что установлен Python 3.11+.
2. Из корня репозитория выполнить:

```powershell
python .\src\robot_tasks_monitor.py
```

## Example Output

```text
Stale tasks:
- id=102, status=IN_PROGRESS, updated_at=2026-04-01T20:20:57.951392+00:00
- id=105, status=IN_PROGRESS, updated_at=2026-04-01T20:11:57.951392+00:00
```

## Notes

- В качестве API используется моковый клиент, чтобы решение можно было показать без внешних зависимостей.
- При необходимости проект легко расширяется до реального HTTP-клиента через `requests`.
- Название репозитория для GitHub я бы рекомендовал оставить: `warehouse-robot-integration-test`.
