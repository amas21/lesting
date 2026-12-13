from datetime import date

import pytest

from habit_tracker import core


def test_add_habit():
    data = core.add_habit({}, "Read")
    assert data == {"Read": []}


def test_add_duplicate_habit_raises():
    with pytest.raises(ValueError):
        core.add_habit({"Read": []}, "Read")


def test_check_in_is_idempotent():
    data = {"Read": []}
    day = date(2026, 1, 5)
    core.check_in(data, "Read", day)
    core.check_in(data, "Read", day)
    assert data["Read"] == ["2026-01-05"]


def test_check_in_unknown_habit_raises():
    with pytest.raises(KeyError):
        core.check_in({}, "Nope")


def test_streak_counts_consecutive_days():
    data = {"Read": []}
    for d in (3, 4, 5):
        core.check_in(data, "Read", date(2026, 1, d))
    assert core.streak(data, "Read", today=date(2026, 1, 5)) == 3


def test_streak_survives_until_end_of_today():
    data = {"Read": ["2026-01-03", "2026-01-04"]}
    assert core.streak(data, "Read", today=date(2026, 1, 5)) == 2


def test_streak_resets_after_a_missed_day():
    data = {"Read": ["2026-01-01", "2026-01-02"]}
    assert core.streak(data, "Read", today=date(2026, 1, 5)) == 0


def test_save_and_load_round_trip(tmp_path):
    path = tmp_path / "habits.json"
    data = {"Read": ["2026-01-05"]}
    core.save(data, path)
    assert core.load(path) == data


def test_load_missing_file_returns_empty(tmp_path):
    assert core.load(tmp_path / "missing.json") == {}
