"""Generate the CraneWatch service ticket dashboard from the fictional CSV."""
import csv
from datetime import date
from pathlib import Path

from board import render

ROOT = Path(__file__).resolve().parent
REPORT_DATE = date(2026, 5, 14)


def load_tickets():
    with (ROOT / "tickets.csv").open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def build_report(tickets, as_of):
    return render(tickets, as_of)


if __name__ == "__main__":
    target = ROOT / "cranewatch.html"
    target.write_text(build_report(load_tickets(), REPORT_DATE), encoding="utf-8")
    print(f"Report written to {target}")
