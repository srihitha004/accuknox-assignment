#!/usr/bin/env python3
"""Problem 3: import user records (name, email) from a CSV file into SQLite.

Rows with a missing name or an invalid email are skipped and reported.
Re-running is safe: email is UNIQUE and duplicates are ignored.

Usage:
    python csv_to_sqlite.py --csv data/users.csv --db users.db
"""
import argparse
import csv
import re
import sqlite3
import sys

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    name  TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
);
"""


def read_users(csv_path: str):
    """Yield (row_number, name, email) from the CSV; header must contain name,email."""
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        fields = {h.strip().lower() for h in (reader.fieldnames or [])}
        if not {"name", "email"} <= fields:
            raise ValueError("CSV must have 'name' and 'email' columns")
        for i, row in enumerate(reader, start=2):  # row 1 is the header
            row = {k.strip().lower(): (v or "").strip() for k, v in row.items() if k}
            yield i, row["name"], row["email"].lower()


def import_users(csv_path: str, db_path: str) -> tuple[int, int, int]:
    """Returns (inserted, duplicates, rejected)."""
    inserted = duplicates = rejected = 0
    with sqlite3.connect(db_path) as conn:
        conn.execute(SCHEMA)
        for line, name, email in read_users(csv_path):
            if not name or not EMAIL_RE.match(email):
                print(f"  skipped line {line}: invalid row (name={name!r}, email={email!r})", file=sys.stderr)
                rejected += 1
                continue
            cur = conn.execute(
                "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", (name, email)
            )
            if cur.rowcount:
                inserted += 1
            else:
                duplicates += 1
    return inserted, duplicates, rejected


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--csv", default="data/users.csv")
    p.add_argument("--db", default="users.db")
    args = p.parse_args()

    try:
        inserted, dups, bad = import_users(args.csv, args.db)
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Inserted {inserted}, duplicates ignored {dups}, rejected {bad}.")
    with sqlite3.connect(args.db) as conn:
        for row in conn.execute("SELECT id, name, email FROM users ORDER BY id"):
            print(row)
    return 0


if __name__ == "__main__":
    sys.exit(main())
