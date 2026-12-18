# School Forms Tracker

A gentle, local-first Python CLI for tracking school permission slips, field trips,
and health forms — one child at a time. Built and maintained by **Asdale Dynamics, LLC**.

No accounts, no cloud, and no personal data leaves your machine. Everything lives in a
single JSON file in the folder where you run the tool. If you've ever found a crumpled
permission slip in a backpack after the deadline already passed, this is for you.

## Why this exists

Parents and guardians already juggle enough. School paperwork tends to scatter across
backpacks, fridges, and email inboxes, and deadlines overlap when you have more than one
child. This tool gives you one place to see every form, who it belongs to, when it's due,
and whether it's signed — with due-date reminders so nothing slips through the cracks.

## Usage

You can run the tool directly from this folder without installing anything:

```bash
python3 -m schoolforms.cli --help
```

Or install it so the `school-forms` command is available everywhere:

```bash
pip install .
```

### Add your children

```bash
python3 -m schoolforms.cli add-child "Maya"
python3 -m schoolforms.cli add-child "Leo"
```

### Add a form for a child

```bash
python3 -m schoolforms.cli add-form Maya "field trip" "Zoo trip" --due 2026-12-20
python3 -m schoolforms.cli add-form Maya "permission slip" "Museum slip" --due 2026-12-18
python3 -m schoolforms.cli add-form Leo "health form" "Immunization record" --due 2027-01-10
```

Valid form types are `permission slip`, `field trip`, and `health form`. Due dates use
`YYYY-MM-DD` format.

### List your forms

All forms:

```bash
python3 -m schoolforms.cli list
```

Forms for one child:

```bash
python3 -m schoolforms.cli list Maya
```

### Check upcoming due dates

See everything due in the next 7 days (overdue forms show first):

```bash
python3 -m schoolforms.cli due
```

Look farther ahead:

```bash
python3 -m schoolforms.cli due --days 30
```

### Mark a form as signed

```bash
python3 -m schoolforms.cli sign f1
```

### Export everything to CSV

```bash
python3 -m schoolforms.cli export forms.csv
```

### Use a different storage file

```bash
python3 -m schoolforms.cli --storage /path/to/school_forms.json list
```

## Commands

| Command | What it does |
|---------|--------------|
| `add-child NAME` | Register a child |
| `add-form CHILD TYPE TITLE --due DATE` | Add a permission slip, field trip, or health form |
| `list [CHILD]` | List all forms, or forms for one child |
| `due [--days N]` | Show unsigned forms due within N days (overdue first) |
| `sign FORM-ID` | Mark a form as signed |
| `remove-form FORM-ID` | Delete a form |
| `export FILE` | Export all forms to CSV |

## Storage

Data lives in `school_forms.json` in the folder where you run the tool. Use `--storage` to
point at a different file. The JSON is human-readable, easy to back up, and easy to move
between devices. Nothing is ever sent anywhere.

## Tests

Run the offline test suite:

```bash
pytest
```

All tests run without a network connection.

## Credit

Built by **Asdale Dynamics, LLC** — beginner-friendly AI education, books, and practical
local tools. Dylan Asdale is a registered nurse turned AI author and founder of Asdale
Dynamics, LLC (Indiana, formed Oct 2026). His book *The Massive AI Manual* and hub site
dylanasdale.github.io explain AI "like a friend would": plain English, step by step, never
condescending.

Copyright (c) 2026 Asdale Dynamics, LLC.

## License

MIT. See LICENSE.
