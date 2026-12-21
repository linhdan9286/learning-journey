# Week 1 Summary (2026-12-10 to 2026-12-18)

## Context

This was the first week of Phase 1 in my 6-month plan to move from project management back into hands-on engineering. The goal of the week was to get back into Python after four years away from coding, set up a daily routine with GitHub and a learning journal, and learn the basic Git workflow.

## TL;DR

- Finished all 5 days of Week 1 in about 16 hours of study, 2 days behind the original plan.
- Rebuilt Python basics: data types, comprehensions, functions, modules, file I/O and error handling.
- Biggest lesson: code that prints the right result is not always correct. I need to test the cases that could break it.

## What I did

- Day 1: Set up Python, Git and the repo. Baseline task: read a CSV file, filter orders and save them to SQLite.
- Day 2: 10 exercises on strings, lists, dicts, sets and comprehensions, each with assert tests.
- Day 3: Split the Day 1 task into three modules: reader, filters and main.
- Day 4: Validated orders from a broken JSON file, wrote an error log and a clean JSON file.
- Day 5: Practiced branches, a merge conflict and my first pull request. Added a README.

## Numbers

- Study days: 5 (planned: 10 to 16 December, finished on 18 December)
- Total study time: about 16 hours (3 to 4 hours per day)
- Pull requests merged: 1

## Hardest parts and how I handled them

- **Forgotten syntax and half-understood concepts.** After four years away from coding, I forgot a lot of syntax and had to look things up often. Some things I only half knew: I could write the code, but I did not fully understand how Python works underneath, for example that `=` does not copy data or that `reversed()` returns an iterator. What helped most was running small experiments in the Python shell to see the real behavior before drawing a conclusion.
- **Unclear requirements.** Some exercises did not say how to handle every case, so my code missed some edge cases. When I wrote down my own decision for a case, like skipping empty names, the code became clearer and easier to test.

## Lessons for next week

- Commit after each small step with a clear message, instead of one commit per day.
- When a requirement is unclear, write down my assumption as a comment before coding, or ask first.