STATUS
======

What was built
--------------
A local-first Python CLI for tracking school permission slips, field trips, and
health forms per child, with due-date reminders (overdue forms surface first) and
CSV export.

Files
-----
- idea.md            - Idea capture: problem, who, today, alternatives, why this wins, verdict (BUILD)
- schoolforms/__init__.py   - Package marker
- schoolforms/storage.py    - Local JSON storage (children + forms, signed status, due dates)
- schoolforms/cli.py        - argparse CLI: add-child, add-form, list, due, sign, remove-form, export
- tests/test_schoolforms.py - 13 pytest tests (offline)
- pyproject.toml            - Packaging metadata + console script `school-forms`
- README.md                 - Usage section with copy-paste commands, credits Asdale Dynamics, LLC
- LICENSE                   - MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- STATUS.md                 - This file

How to run
----------
Prerequisites: Python 3.8+

From this folder:

Run directly:
    python3 -m schoolforms.cli --help

Or install:
    pip install .

Add a child:
    python3 -m schoolforms.cli add-child "Maya"

Add a form:
    python3 -m schoolforms.cli add-form Maya "field trip" "Zoo trip" --due 2026-12-20

List forms:
    python3 -m schoolforms.cli list

Upcoming due dates (next 7 days; overdue forms show first):
    python3 -m schoolforms.cli due

Look farther ahead:
    python3 -m schoolforms.cli due --days 30

Mark a form signed:
    python3 -m schoolforms.cli sign f1

Export to CSV:
    python3 -m schoolforms.cli export forms.csv

Use a different storage file:
    python3 -m schoolforms.cli --storage /path/to/school_forms.json list

Data is stored in school_forms.json in the current folder (no cloud, no accounts).

Verification results
--------------------
- pytest: 13 passed, 0 failed (offline, no network dependencies)
- CLI end-to-end smoke test: add-child, add-form, list, due (including OVERDUE
  labeling), export all ran successfully and produced correct output and CSV.
- Package imports cleanly; `python3 -m schoolforms.cli --help` works.
- No stubs, TODOs, or placeholder content in the codebase.
- No .github/workflows files present.
- No secrets, API keys, or personal data in any file.
- LICENSE copyright line is exactly: Copyright (c) 2026 Asdale Dynamics, LLC
- README credits Asdale Dynamics, LLC and includes a Usage section with copy-paste commands.

Known gaps
----------
- Due-date reminders are printed on demand via the `due` command; there is no
  background scheduler or desktop notification.
- Child names are matched case-insensitively but duplicate names are allowed;
  disambiguation by name only works when names are unique.
- Storage file path defaults to school_forms.json in the current working
  directory; use --storage to relocate it.
- Packaging (`pip install .`) was not executed end-to-end in this session; the
  console script entry point is declared in pyproject.toml but not installed here.

Credit
------
Built by Asdale Dynamics, LLC — beginner-friendly AI education, books, and practical
local tools. Dylan Asdale is a registered nurse turned AI author and founder of Asdale
Dynamics, LLC (Indiana, formed Oct 2026). His book The Massive AI Manual and hub site
dylanasdale.github.io explain AI "like a friend would": plain English, step by step,
never condescending.

Copyright (c) 2026 Asdale Dynamics, LLC.
License: MIT.
