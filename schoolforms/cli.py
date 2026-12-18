"""Command-line interface for the school forms tracker."""

import argparse
import csv
import sys
from datetime import date, timedelta

from .storage import DEFAULT_STORAGE, Storage


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="school-forms",
        description="Track school permission slips, field trips, and health forms per child.",
    )
    parser.add_argument(
        "--storage",
        default=None,
        help="Path to JSON storage file (default: school_forms.json in the current folder)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("add-child", help="Add a child")
    p.add_argument("name", help="Child's name")

    p = sub.add_parser("add-form", help="Add a form for a child")
    p.add_argument("child", help="Child's name")
    p.add_argument(
        "form_type",
        choices=["permission slip", "field trip", "health form"],
        help="Type of form",
    )
    p.add_argument("title", help="Form title, e.g. 'Zoo field trip'")
    p.add_argument("--due", required=True, help="Due date in YYYY-MM-DD format")

    p = sub.add_parser("list", help="List forms")
    p.add_argument("child", nargs="?", help="Child's name (optional; lists all forms when omitted)")

    p = sub.add_parser("due", help="Show upcoming unsigned due dates")
    p.add_argument("--days", type=int, default=7, help="Look ahead this many days (default: 7)")

    p = sub.add_parser("sign", help="Mark a form as signed")
    p.add_argument("form_id", help="Form id, e.g. f1")

    p = sub.add_parser("remove-form", help="Remove a form")
    p.add_argument("form_id", help="Form id, e.g. f1")

    p = sub.add_parser("export", help="Export all forms to CSV")
    p.add_argument("file", help="Output CSV file path")

    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    storage_path = args.storage or DEFAULT_STORAGE
    storage = Storage(storage_path)

    if args.command == "add-child":
        child = storage.add_child(args.name)
        print(f"Added child {child.name} (id {child.id})")
        return 0

    if args.command == "add-form":
        child = storage.child_by_name(args.child)
        if child is None:
            print(f"Error: child '{args.child}' not found", file=sys.stderr)
            return 1
        try:
            date.fromisoformat(args.due)
        except ValueError:
            print(f"Error: due date '{args.due}' is not valid YYYY-MM-DD", file=sys.stderr)
            return 1
        form = storage.add_form(child.id, args.form_type, args.title, args.due)
        print(
            f"Added {args.form_type} '{args.title}' for {child.name} "
            f"(id {form.id}, due {args.due})"
        )
        return 0

    if args.command == "list":
        if args.child:
            child = storage.child_by_name(args.child)
            if child is None:
                print(f"Error: child '{args.child}' not found", file=sys.stderr)
                return 1
            forms = storage.forms_for_child(child.id)
            print(f"Forms for {child.name}:")
        else:
            forms = storage.all_forms()
            print("All forms:")
        if not forms:
            print("  (none)")
            return 0
        for form in forms:
            child = storage.find_child(form.child_id)
            cname = child.name if child else "unknown"
            status = "signed" if form.signed else "unsigned"
            print(
                f"  {form.id} [{status}] {form.form_type}: {form.title} "
                f"(child: {cname}, due: {form.due})"
            )
        return 0

    if args.command == "due":
        upcoming = storage.upcoming(args.days)
        today = date.today()
        print(f"Forms due within {args.days} days (by {today + timedelta(days=args.days)}):")
        if not upcoming:
            print("  (none)")
            return 0
        for form in upcoming:
            child = storage.find_child(form.child_id)
            cname = child.name if child else "unknown"
            due = date.fromisoformat(form.due)
            tag = "OVERDUE" if due < today else "due"
            print(f"  {form.id} [{tag}] {form.form_type}: {form.title} (child: {cname}, due: {form.due})")
        return 0

    if args.command == "sign":
        if not storage.sign_form(args.form_id):
            print(f"Error: form '{args.form_id}' not found", file=sys.stderr)
            return 1
        form = storage.find_form(args.form_id)
        child = storage.find_child(form.child_id)
        print(f"Marked {form.form_type} '{form.title}' for {child.name} as signed")
        return 0

    if args.command == "remove-form":
        if not storage.remove_form(args.form_id):
            print(f"Error: form '{args.form_id}' not found", file=sys.stderr)
            return 1
        print(f"Removed form {args.form_id}")
        return 0

    if args.command == "export":
        forms = storage.all_forms()
        with open(args.file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["id", "child_id", "child_name", "form_type", "title", "due", "signed"])
            for form in forms:
                child = storage.find_child(form.child_id)
                cname = child.name if child else ""
                writer.writerow(
                    [form.id, form.child_id, cname, form.form_type, form.title, form.due, form.signed]
                )
        print(f"Exported {len(forms)} forms to {args.file}")
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
