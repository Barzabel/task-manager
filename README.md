# Task Manager

[![CI](https://github.com/Barzabel/task-manager/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Barzabel/task-manager/actions/workflows/ci.yml)

Консольный менеджер задач на Python. Команда `add` сохраняет задачу в JSON, а `list` показывает список по порядку.

## Стек технологий

Python 3.11, argparse и JSON для локального хранения. Для разработки нужны pytest и Ruff.

## Установка

```sh
git clone git@github.com:Barzabel/task-manager.git
cd task-manager
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# Linux и macOS
# source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Использование

```sh
python src/main.py --help
python src/main.py add "Купить хлеб"
python src/main.py list
```

По умолчанию данные сохраняются в `.tasks.json` в текущем каталоге.
Для отдельного списка укажите `--file study.json` перед командой `add` или `list`.
Личные списки храните вне репозитория.

## Проверка

```sh
python -m ruff check src tests
python -m pytest tests -q
```

## Структура проекта

- [src](src) — команды и хранение задач.
- [tests](tests) — проверки программы через командную строку.
- [docs](docs/architecture.md) — устройство проекта.

## Лицензия

[MIT](LICENSE)
