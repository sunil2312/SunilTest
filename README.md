# SunilTest

Two tracks running side by side:

1. **Week-by-week coding practice** (`week1/`, …) — Python fundamentals with tests.
2. **App build** (`app/`) — a Flask *Learning Tracker* to log each day's study session and see weekly progress.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q          # runs exercise + app tests
python run.py      # app at http://127.0.0.1:5000
```

## Week 1 — Python fundamentals

| Day | File | Topics | Exercises |
|-----|------|--------|-----------|
| 1 | `week1/day1_basics.py` | variables, types, arithmetic | °C→°F, circle area, swap, simple interest |
| 2 | `week1/day2_control_flow.py` | if/else, loops | FizzBuzz, is_prime, grade, sum of digits |
| 3 | `week1/day3_functions_strings.py` | functions, strings, recursion | palindrome, vowels, reverse words, factorial |
| 4 | `week1/day4_collections.py` | lists, sets, dicts | word frequency, dedupe, second largest, two-sum |
| 5 | `week1/day5_files_errors.py` | file I/O, JSON, CSV, exceptions | safe divide, JSON save/load, grade-book averages |

Tests: `tests/test_week1.py`. Practice tip: delete a function body, then rewrite it until the tests pass again.

## App — Learning Tracker (week 1 milestone)

- Log a session: date, week, topic, minutes, notes
- Mark sessions done / delete them
- Weekly summary (sessions, hours, done count) and filter by week
- SQLite storage in `instance/tracker.db`

Next app milestones (week 2+): edit sessions, streaks, JSON export, charts.
