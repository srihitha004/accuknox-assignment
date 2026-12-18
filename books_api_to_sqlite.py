#!/usr/bin/env python3
"""Problem 1: fetch books from a REST API, store in SQLite, display them.

Default API: Open Library search (https://openlibrary.org/search.json).
Each doc has `title`, `author_name` (list) and `first_publish_year`.

Usage:
    python books_api_to_sqlite.py --query "python programming" --limit 20
    python books_api_to_sqlite.py --offline          # use bundled sample data
"""
import argparse
import json
import sqlite3
import sys
from pathlib import Path

import requests

API_URL = "https://openlibrary.org/search.json"
DB_PATH = "books.db"
SAMPLE_FILE = Path(__file__).parent / "data" / "sample_books.json"

SCHEMA = """
CREATE TABLE IF NOT EXISTS books (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    title            TEXT NOT NULL,
    author           TEXT NOT NULL,
    publication_year INTEGER
);
-- NULLs are distinct in a plain UNIQUE constraint, so books with no year would
-- be duplicated on every run. COALESCE makes "no year" compare equal.
CREATE UNIQUE INDEX IF NOT EXISTS ux_books
    ON books (title, author, COALESCE(publication_year, 0));
"""


def fetch_books(query: str, limit: int, timeout: int = 15) -> list[dict]:
    """Call the API and normalise records to {title, author, publication_year}."""
    resp = requests.get(
        API_URL,
        params={"q": query, "limit": limit, "fields": "title,author_name,first_publish_year"},
        timeout=timeout,
    )
    resp.raise_for_status()
    return normalise(resp.json().get("docs", []))


def load_sample() -> list[dict]:
    with open(SAMPLE_FILE, encoding="utf-8") as f:
        return normalise(json.load(f)["docs"])


def normalise(docs: list[dict]) -> list[dict]:
    books = []
    for d in docs:
        title = (d.get("title") or "").strip()
        if not title:
            continue  # skip malformed records
        authors = d.get("author_name") or ["Unknown"]
        books.append(
            {
                "title": title,
                "author": ", ".join(authors),
                "publication_year": d.get("first_publish_year"),
            }
        )
    return books


def store_books(db_path: str, books: list[dict]) -> int:
    """Insert books (parameterised SQL); duplicates are ignored. Returns rows added."""
    with sqlite3.connect(db_path) as conn:
        conn.executescript(SCHEMA)
        before = conn.total_changes
        conn.executemany(
            "INSERT OR IGNORE INTO books (title, author, publication_year) "
            "VALUES (:title, :author, :publication_year)",
            books,
        )
        return conn.total_changes - before


def display_books(db_path: str) -> None:
    with sqlite3.connect(db_path) as conn:
        rows = conn.execute(
            "SELECT id, title, author, publication_year FROM books ORDER BY id"
        ).fetchall()
    print(f"{'ID':<4} {'Title':<45} {'Author':<30} Year")
    print("-" * 90)
    for id_, title, author, year in rows:
        print(f"{id_:<4} {title[:44]:<45} {author[:29]:<30} {year or 'n/a'}")
    print(f"\n{len(rows)} book(s) in {db_path}")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--query", default="python programming")
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--db", default=DB_PATH)
    p.add_argument("--offline", action="store_true", help="use bundled sample data, no network")
    args = p.parse_args()

    try:
        books = load_sample() if args.offline else fetch_books(args.query, args.limit)
    except requests.RequestException as exc:
        print(f"API request failed ({exc}); falling back to sample data.", file=sys.stderr)
        books = load_sample()

    added = store_books(args.db, books)
    print(f"Fetched {len(books)} book(s), inserted {added} new.\n")
    display_books(args.db)
    return 0


if __name__ == "__main__":
    sys.exit(main())
