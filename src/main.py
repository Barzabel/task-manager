"""Консольный менеджер задач с локальным хранением."""

import argparse
import json
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile


def read_tasks(path: Path) -> list[str]:
    try:
        tasks = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []
    if not isinstance(tasks, list) or not all(
        isinstance(item, str) and item.strip() for item in tasks
    ):
        raise ValueError("Ожидался список непустых строк")
    return tasks


def save_tasks(path: Path, tasks: list[str]) -> None:
    with NamedTemporaryFile(dir=path.parent, delete=False) as output:
        temp = Path(output.name)
    try:
        temp.write_text(json.dumps(tasks, ensure_ascii=False) + "\n", encoding="utf-8")
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Локальный список задач")
    parser.add_argument("--file", type=Path, default=Path(".tasks.json"), help="Файл JSON")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="Добавить задачу")
    add.add_argument("title", help="Название задачи")
    commands.add_parser("list", help="Показать задачи")
    args = parser.parse_args()
    if args.command == "add" and not args.title.strip():
        parser.error("Укажите непустое название")
    try:
        tasks = read_tasks(args.file)
        if args.command == "add":
            tasks.append(args.title.strip())
            save_tasks(args.file, tasks)
            print(f"[OK] Задача добавлена: {tasks[-1]}")
        elif not tasks:
            print("[INFO] Список задач пуст.")
        else:
            for number, title in enumerate(tasks, 1):
                print(f"{number}. {title}")
    except (OSError, ValueError) as error:
        print(f"Ошибка хранилища: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
