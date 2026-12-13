"""Core logic: storing habits and calculating streaks."""

import json
from datetime import date, timedelta
from pathlib import Path

DEFAULT_FILE = Path.home() / ".habit_tracker.json"


def load(path=DEFAULT_FILE):
    """Load habits from disk. Returns an empty dict if the file doesn't exist."""
    path = Path(path)
    if not path.exists():
        return {}
    return json.loads(path.read_text())


def save(data, path=DEFAULT_FILE):
    """Write habits to disk."""
    Path(path).write_text(json.dumps(data, indent=2))


def add_habit(data, name):
    """Start tracking a new habit."""
    if name in data:
        raise ValueError(f"Habit '{name}' already exists.")
    data[name] = []
    return data


def check_in(data, name, day=None):
    """Record a check-in for a habit (defaults to today)."""
    if name not in data:
        raise KeyError(f"Habit '{name}' not found. Add it first.")
    day_str = (day or date.today()).isoformat()
    if day_str not in data[name]:
        data[name].append(day_str)
        data[name].sort()
    return data


def streak(data, name, today=None):
    """Count consecutive days checked in, ending today or yesterday."""
    if name not in data:
        raise KeyError(f"Habit '{name}' not found.")
    today = today or date.today()
    days = {date.fromisoformat(d) for d in data[name]}
    current = today if today in days else today - timedelta(days=1)
    count = 0
    while current in days:
        count += 1
        current -= timedelta(days=1)
    return count
