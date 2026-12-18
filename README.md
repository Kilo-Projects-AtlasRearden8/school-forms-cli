# School Forms Tracker

A local-first Python CLI for tracking school permission slips, field trips, and health forms per child, with due-date reminders and CSV export. Built and maintained by **Asdale Dynamics, LLC**.

No accounts, no cloud, and no personal data leaves your machine. Everything is stored in a single JSON file in your current folder.

## Usage

Install from the current folder:

```bash
pip install .
```

Or run directly without installing:

```bash
python -m schoolforms.cli --help
```

Add your children:

```bash
python -m schoolforms.cli add-child "Maya"
python -m schoolforms.cli add-child "Leo"
```

Add forms for each child:

```bash
python -m schoolforms.cli add-form Maya "field trip" "Zoo trip" --due 2026-12-20
python -m schoolforms.cli add-form Maya "permission slip" "Museum slip" --due 2026-12-18
python -m schoolforms.cli add-form Leo "health form" "Immunization record" --due 2027-01-10
```

List all forms:

```bash
python -m schoolforms.cli list
```

List forms for one child:

```bash
python -m schoolforms.cli list Maya
```

Check upcoming due dates (next 7 days by default):

```bash
python -m schoolforms.cli due
```

Look farther ahead:

```bash
python -m schoolforms.cli due --days 30
```

Mark a form as signed:

```bash
python -m schoolforms.cli sign f1
```

Export all forms to CSV:

```bash
python -m schoolforms.cli export forms.csv
```

Use a different storage file:

```bash
python -m schoolforms.cli --storage /path/to/school_forms.json list
```

## Commands

| Command | Purpose |
|---------|---------|
| `add-child NAME` | Register a child |
| `add-form CHILD TYPE TITLE --due DATE` | Add a permission slip, field trip, or health form |
| `list [CHILD]` | List all forms, or forms for one child |
| `due [--days N]` | Show unsigned forms due within N days |
| `sign FORM-ID` | Mark a form as signed |
| `remove-form FORM-ID` | Delete a form |
| `export FILE` | Export all forms to CSV |

## Storage

Data lives in `school_forms.json` in the folder where you run the tool. Use `--storage` to point at a different file. The JSON is human-readable and easy to back up or move between devices.

## Tests

Run the offline test suite:

```bash
pytest
```

## Credit

Built by **Asdale Dynamics, LLC** — beginner-friendly AI education, books, and practical local tools. Copyright (c) 2026 Asdale Dynamics, LLC.

## License

MIT. See LICENSE.
