"""Local JSON storage for children and school forms."""

import json
import os
from dataclasses import asdict, dataclass, field
from datetime import date, timedelta
from typing import List, Optional


DEFAULT_STORAGE = "school_forms.json"


VALID_FORM_TYPES = ("permission slip", "field trip", "health form")


@dataclass
class Child:
    id: str
    name: str


@dataclass
class Form:
    id: str
    child_id: str
    form_type: str
    title: str
    due: str
    signed: bool = False


@dataclass
class Database:
    children: List[Child] = field(default_factory=list)
    forms: List[Form] = field(default_factory=list)
    next_child_id: int = 1
    next_form_id: int = 1


class Storage:
    """Reads/writes a single local JSON file holding all children and forms."""

    def __init__(self, path: str = DEFAULT_STORAGE):
        self.path = path
        self.db = Database()
        self._load()

    def _load(self) -> None:
        if not os.path.exists(self.path):
            self.db = Database()
            return
        with open(self.path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.db = Database(
            children=[Child(**c) for c in data.get("children", [])],
            forms=[Form(**f) for f in data.get("forms", [])],
            next_child_id=int(data.get("next_child_id", 1)),
            next_form_id=int(data.get("next_form_id", 1)),
        )

    def save(self) -> None:
        data = {
            "children": [asdict(c) for c in self.db.children],
            "forms": [asdict(f) for f in self.db.forms],
            "next_child_id": self.db.next_child_id,
            "next_form_id": self.db.next_form_id,
        }
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def add_child(self, name: str) -> Child:
        child = Child(id=f"c{self.db.next_child_id}", name=name)
        self.db.next_child_id += 1
        self.db.children.append(child)
        self.save()
        return child

    def find_child(self, child_id: str) -> Optional[Child]:
        for child in self.db.children:
            if child.id == child_id:
                return child
        return None

    def child_by_name(self, name: str) -> Optional[Child]:
        for child in self.db.children:
            if child.name.lower() == name.lower():
                return child
        return None

    def add_form(self, child_id: str, form_type: str, title: str, due: str) -> Form:
        if form_type not in VALID_FORM_TYPES:
            raise ValueError(f"unknown form type: {form_type}")
        date.fromisoformat(due)
        form = Form(
            id=f"f{self.db.next_form_id}",
            child_id=child_id,
            form_type=form_type,
            title=title,
            due=due,
            signed=False,
        )
        self.db.next_form_id += 1
        self.db.forms.append(form)
        self.save()
        return form

    def find_form(self, form_id: str) -> Optional[Form]:
        for form in self.db.forms:
            if form.id == form_id:
                return form
        return None

    def sign_form(self, form_id: str) -> bool:
        form = self.find_form(form_id)
        if form is None:
            return False
        form.signed = True
        self.save()
        return True

    def remove_form(self, form_id: str) -> bool:
        for index, form in enumerate(self.db.forms):
            if form.id == form_id:
                self.db.forms.pop(index)
                self.save()
                return True
        return False

    def forms_for_child(self, child_id: str) -> List[Form]:
        return [form for form in self.db.forms if form.child_id == child_id]

    def all_forms(self) -> List[Form]:
        return list(self.db.forms)

    def upcoming(self, days: int = 7) -> List[Form]:
        today = date.today()
        limit = today + timedelta(days=days)
        result = []
        for form in self.db.forms:
            if form.signed:
                continue
            due = date.fromisoformat(form.due)
            if due <= limit:
                result.append(form)
        result.sort(key=lambda form: (date.fromisoformat(form.due) >= today, form.due))
        return result
