"""Проверка CLI с отдельным каталогом на каждый тест."""

import subprocess
import sys
from pathlib import Path

import pytest

CLI = Path(__file__).resolve().parents[1] / "src" / "main.py"


def run(folder, *args):
    return subprocess.run(
        [sys.executable, "-X", "utf8", str(CLI), *args],
        cwd=folder, capture_output=True, encoding="utf-8",
    )


def test_add_and_list(tmp_path):
    for name in ["Купить хлеб", "Сдать отчёт"]:
        result = run(tmp_path, "add", name)
        assert result.returncode == 0
        assert name in result.stdout
    listing = run(tmp_path, "list")
    assert listing.returncode == 0
    assert listing.stdout.splitlines() == ["1. Купить хлеб", "2. Сдать отчёт"]


def test_empty_list(tmp_path):
    result = run(tmp_path, "list")
    assert result.returncode == 0
    assert "Список задач пуст" in result.stdout
    assert not (tmp_path / ".tasks.json").exists()


def test_separate_files(tmp_path):
    run(tmp_path, "--file", "study.json", "add", "Написать тест")
    assert "Написать тест" in run(tmp_path, "--file", "study.json", "list").stdout
    assert "Список задач пуст" in run(tmp_path, "list").stdout


@pytest.mark.parametrize("args", [["add", "  "], ["add"], ["remove"], []])
def test_invalid_input(tmp_path, args):
    assert run(tmp_path, *args).returncode == 2
    assert not (tmp_path / ".tasks.json").exists()


@pytest.mark.parametrize("bad", ["{", "{}", "[42]", '[""]'])
def test_corrupt_file_is_preserved(tmp_path, bad):
    path = tmp_path / ".tasks.json"
    path.write_text(bad, encoding="utf-8")
    result = run(tmp_path, "add", "Не затирать")
    assert result.returncode == 1
    assert "Ошибка хранилища" in result.stderr
    assert path.read_text(encoding="utf-8") == bad
