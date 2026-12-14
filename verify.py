"""Independent acceptance check. Run after the feature, outside the unit suite."""
from datetime import date
from pathlib import Path

import report
from board import render


def check(ok, message):
    if not ok:
        raise SystemExit("CHECK FAILED — " + message)


def main():
    check(callable(getattr(report, "is_overdue", None)), "Add is_overdue(ticket, as_of) in report.py")
    day = date(2026, 5, 14)
    tickets = report.load_tickets()
    wanted = {"SD-104", "SD-103"}
    check(report.REPORT_DATE == day, "Keep the report date fixed")
    check([t["id"] for t in tickets] == ["SD-104","SD-101","SD-102","SD-106","SD-103","SD-105"], "Keep the original input")
    for status, due, result in [
        ("Open", "2024-02-29", True), ("Open", "2024-03-01", False),
        ("Open", "2024-03-02", False), ("Closed", "2024-02-27", False),
    ]:
        row = dict(tickets[0], id="DEMO", due=due, status=status)
        stamp = date(2024, 3, 1)
        check(report.is_overdue(row, stamp) is result, f"Check {status} due {due} as of {stamp}")
        expected = render([row], stamp, {"DEMO"} if result else set())
        check(report.build_report([row], stamp) == expected, "Use the supplied date and show zero if none are overdue")
    expected = render(tickets, day, wanted)
    check(report.build_report(tickets, day) == expected, "Expected only SD-104 and SD-103, in the original table")
    path = Path(__file__).with_name("cranewatch.html")
    check(path.is_file() and path.read_text(encoding="utf-8") == expected, "Regenerate cranewatch.html with report.py")
    print("PASS — 2 overdue | SD-104, SD-103 | boundary cases and saved report verified")


if __name__ == "__main__":
    main()
