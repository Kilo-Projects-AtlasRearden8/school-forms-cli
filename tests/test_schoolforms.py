"""Tests for the school forms tracker (offline, pytest)."""

import csv
import os
import tempfile
from datetime import date, timedelta

from schoolforms.cli import main
from schoolforms.storage import Storage


def temp_path() -> str:
    fd, path = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    os.unlink(path)
    return path


def test_add_child(tmp_path):
    path = str(tmp_path / "forms.json")
    assert main(["--storage", path, "add-child", "Maya"]) == 0
    storage = Storage(path)
    assert storage.child_by_name("Maya").name == "Maya"
    assert storage.child_by_name("Maya").id == "c1"


def test_add_child_duplicate_names_allowed(tmp_path):
    path = str(tmp_path / "forms.json")
    assert main(["--storage", path, "add-child", "Maya"]) == 0
    assert main(["--storage", path, "add-child", "Maya"]) == 0
    storage = Storage(path)
    assert len(storage.db.children) == 2


def test_add_form_unknown_child(tmp_path):
    path = str(tmp_path / "forms.json")
    main(["--storage", path, "add-child", "Maya"])
    assert main(["--storage", path, "add-form", "Nobody", "field trip", "Zoo", "--due", "2026-12-20"]) == 1


def test_add_form_invalid_date(tmp_path):
    path = str(tmp_path / "forms.json")
    main(["--storage", path, "add-child", "Maya"])
    assert main(["--storage", path, "add-form", "Maya", "field trip", "Zoo", "--due", "not-a-date"]) == 1


def test_add_form_and_list(tmp_path):
    path = str(tmp_path / "forms.json")
    main(["--storage", path, "add-child", "Maya"])
    assert main(["--storage", path, "add-form", "Maya", "field trip", "Zoo trip", "--due", "2026-12-20"]) == 0
    storage = Storage(path)
    forms = storage.forms_for_child(storage.child_by_name("Maya").id)
    assert len(forms) == 1
    assert forms[0].form_type == "field trip"
    assert forms[0].title == "Zoo trip"
    assert forms[0].signed is False


def test_list_child_not_found(tmp_path):
    path = str(tmp_path / "forms.json")
    assert main(["--storage", path, "list", "Nobody"]) == 1


def test_sign_form(tmp_path):
    path = str(tmp_path / "forms.json")
    main(["--storage", path, "add-child", "Maya"])
    main(["--storage", path, "add-form", "Maya", "health form", "Immunization", "--due", "2026-12-20"])
    storage = Storage(path)
    form_id = storage.all_forms()[0].id
    assert main(["--storage", path, "sign", form_id]) == 0
    storage = Storage(path)
    assert storage.find_form(form_id).signed is True
    assert main(["--storage", path, "sign", "nope"]) == 1


def test_remove_form(tmp_path):
    path = str(tmp_path / "forms.json")
    main(["--storage", path, "add-child", "Maya"])
    main(["--storage", path, "add-form", "Maya", "permission slip", "Slip", "--due", "2026-12-20"])
    storage = Storage(path)
    form_id = storage.all_forms()[0].id
    assert main(["--storage", path, "remove-form", form_id]) == 0
    storage = Storage(path)
    assert storage.find_form(form_id) is None
    assert main(["--storage", path, "remove-form", "nope"]) == 1


def test_upcoming_excludes_signed_and_far(tmp_path):
    path = str(tmp_path / "forms.json")
    main(["--storage", path, "add-child", "Maya"])
    storage = Storage(path)
    child = storage.child_by_name("Maya")
    today = date.today()
    soon = storage.add_form(child.id, "field trip", "Soon", (today + timedelta(days=2)).isoformat())
    late = storage.add_form(child.id, "field trip", "Late", (today + timedelta(days=30)).isoformat())
    signed = storage.add_form(child.id, "health form", "Signed", (today + timedelta(days=1)).isoformat())
    storage.sign_form(signed.id)
    upcoming = storage.upcoming(7)
    assert len(upcoming) == 1
    assert upcoming[0].id == soon.id


def test_upcoming_includes_overdue_and_sorts_first(tmp_path):
    path = str(tmp_path / "forms.json")
    main(["--storage", path, "add-child", "Maya"])
    storage = Storage(path)
    child = storage.child_by_name("Maya")
    today = date.today()
    overdue = storage.add_form(
        child.id, "permission slip", "Overdue slip", (today - timedelta(days=2)).isoformat()
    )
    soon = storage.add_form(child.id, "field trip", "Soon", (today + timedelta(days=2)).isoformat())
    upcoming = storage.upcoming(7)
    ids = [form.id for form in upcoming]
    assert overdue.id in ids
    assert soon.id in ids
    assert ids.index(overdue.id) < ids.index(soon.id)


def test_export_csv(tmp_path):
    path = str(tmp_path / "forms.json")
    out = str(tmp_path / "out.csv")
    main(["--storage", path, "add-child", "Maya"])
    main(["--storage", path, "add-form", "Maya", "field trip", "Zoo trip", "--due", "2026-12-20"])
    assert main(["--storage", path, "export", out]) == 0
    with open(out, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    assert rows[0] == ["id", "child_id", "child_name", "form_type", "title", "due", "signed"]
    assert len(rows) == 2
    assert rows[1][2] == "Maya"
    assert rows[1][3] == "field trip"
    assert rows[1][4] == "Zoo trip"
    assert rows[1][5] == "2026-12-20"
    assert rows[1][6] == "False"


def test_upcoming_includes_overdue(tmp_path):
    path = str(tmp_path / "forms.json")
    main(["--storage", path, "add-child", "Maya"])
    storage = Storage(path)
    child = storage.child_by_name("Maya")
    today = date.today()
    overdue = storage.add_form(
        child.id, "permission slip", "Overdue slip", (today - timedelta(days=2)).isoformat()
    )
    soon = storage.add_form(child.id, "field trip", "Soon", (today + timedelta(days=2)).isoformat())
    upcoming = storage.upcoming(7)
    ids = [form.id for form in upcoming]
    assert overdue.id in ids
    assert soon.id in ids
    # overdue sorts before upcoming
    assert ids.index(overdue.id) < ids.index(soon.id)


def test_storage_round_trip(tmp_path):
    path = str(tmp_path / "forms.json")
    s1 = Storage(path)
    c = s1.add_child("Maya")
    s1.add_form(c.id, "permission slip", "Slip", "2026-12-20")
    s2 = Storage(path)
    assert s2.child_by_name("Maya") is not None
    assert len(s2.all_forms()) == 1
    assert s2.all_forms()[0].signed is False
