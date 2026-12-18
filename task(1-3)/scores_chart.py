#!/usr/bin/env python3
"""Problem 2: fetch student test scores from an API, compute the average, plot a bar chart.

Assumed JSON shape (list of objects):
    [{"name": "Asha", "score": 88}, ...]
A wrapper object such as {"students": [...]} or {"data": [...]} is also accepted.

Usage:
    python scores_chart.py --url https://example.com/api/scores
    python scores_chart.py --offline        # use bundled sample data
"""
import argparse
import json
import statistics
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # headless-safe; we save to a file
import matplotlib.pyplot as plt
import requests

SAMPLE_FILE = Path(__file__).parent / "data" / "sample_scores.json"


def fetch_scores(url: str, timeout: int = 15) -> list[dict]:
    resp = requests.get(url, timeout=timeout)
    resp.raise_for_status()
    return parse(resp.json())


def load_sample() -> list[dict]:
    with open(SAMPLE_FILE, encoding="utf-8") as f:
        return parse(json.load(f))


def parse(payload) -> list[dict]:
    """Accept a bare list or a dict wrapping one; keep only records with a numeric score."""
    if isinstance(payload, dict):
        payload = next((v for v in payload.values() if isinstance(v, list)), [])
    out = []
    for rec in payload:
        try:
            out.append({"name": str(rec["name"]), "score": float(rec["score"])})
        except (KeyError, TypeError, ValueError):
            continue  # skip malformed records
    return out


def plot(students: list[dict], average: float, out_path: str) -> None:
    names = [s["name"] for s in students]
    scores = [s["score"] for s in students]
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(names, scores, color="#3b6ea5")
    ax.axhline(average, color="#c0392b", linestyle="--", label=f"Average: {average:.2f}")
    ax.bar_label(bars, fmt="%.0f", padding=2)
    ax.set_ylim(0, 105)
    ax.set_xlabel("Student")
    ax.set_ylabel("Test score")
    ax.set_title("Student test scores")
    ax.legend()
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--url", default="https://example.com/api/scores", help="scores API endpoint")
    p.add_argument("--out", default="scores_chart.png")
    p.add_argument("--offline", action="store_true", help="use bundled sample data, no network")
    args = p.parse_args()

    try:
        students = load_sample() if args.offline else fetch_scores(args.url)
    except (requests.RequestException, ValueError) as exc:
        print(f"API request failed ({exc}); falling back to sample data.", file=sys.stderr)
        students = load_sample()

    if not students:
        print("No valid score records found.", file=sys.stderr)
        return 1

    average = statistics.fmean(s["score"] for s in students)
    print(f"Students: {len(students)}")
    print(f"Average score: {average:.2f}")
    plot(students, average, args.out)
    print(f"Chart saved to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
