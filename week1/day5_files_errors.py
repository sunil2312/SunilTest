"""Day 5 - File I/O, exceptions, and a mini project (grade book)."""
import csv
import json
from pathlib import Path


def safe_divide(a: float, b: float) -> float | None:
    try:
        return a / b
    except ZeroDivisionError:
        return None


def count_lines(path: str | Path) -> int:
    with open(path, encoding="utf-8") as f:
        return sum(1 for _ in f)


def save_json(data, path: str | Path) -> None:
    Path(path).write_text(json.dumps(data, indent=2), encoding="utf-8")


def load_json(path: str | Path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def gradebook_averages(csv_path: str | Path) -> dict[str, float]:
    """Read a CSV with columns name,score and return each student's average."""
    totals: dict[str, list[float]] = {}
    with open(csv_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                score = float(row["score"])
            except (KeyError, ValueError):
                continue  # skip bad rows
            totals.setdefault(row["name"].strip(), []).append(score)
    return {name: round(sum(s) / len(s), 2) for name, s in totals.items()}
