# Learning Journey

My daily practice log as I move from project management back into hands-on engineering, focusing on backend and data engineering with Python.

## About

I worked as a project manager for four years after studying computer science. I am now rebuilding my technical skills full-time, starting with Python fundamentals, SQL and backend development. This repository holds my daily exercises, notes and weekly reviews.

## Structure

```
learning-journey/
├── journal/          Daily learning journal and weekly summaries
├── week-01/
│   ├── data/         Sample datasets used during the week
│   ├── day01/        Baseline task: read a CSV file, filter orders, save to SQLite
│   ├── day02/        Python basics: strings, lists, dicts, sets, comprehensions
│   ├── day03/        Functions and modules: split one script into reader, filters and main
│   └── day04/        File I/O and error handling: validate orders and write an error log
```

## Progress

### Week 1: Python fundamentals
- [x] Day 1: Environment setup and baseline task (CSV to SQLite)
- [x] Day 2: Data types and comprehensions, 10 exercises with assert tests
- [x] Day 3: Functions and modules
- [x] Day 4: Reading and writing files, exceptions, data validation
- [ ] Day 5: Git branches, merge conflicts and pull requests

## How to run

Requires Python 3.14. All scripts use only the standard library.

Run each script from the repository root:

```bash
python3 week-01/day01/baseline.py
python3 week-01/day02/basic.py
python3 week-01/day03/main.py
python3 week-01/day04/validate.py
```