# Habit Tracker

A small command-line tool for tracking daily habits and keeping streaks alive.

## Features

- Add habits you want to track
- Check in once per day
- See your current streak for each habit
- Data is stored locally in a simple JSON file

## Installation

Requires Python 3.9 or newer.

```bash
git clone https://github.com/amas21/lesting.git
cd lesting
pip install -e .
```

## Usage

```bash
habit add "Read 20 pages"      # start tracking a habit
habit check "Read 20 pages"    # check in for today
habit list                     # show all habits and current streaks
```

Your data lives in `~/.habit_tracker.json`.

## Running the tests

```bash
pip install -e ".[dev]"
pytest
```

## Project structure

```
src/habit_tracker/   the application code
tests/               automated tests
.github/workflows/   runs the tests on every push
```

## Contributing

Ideas and pull requests are welcome. Please run `pytest` before opening a PR.

## License

MIT. See [LICENSE](LICENSE).
