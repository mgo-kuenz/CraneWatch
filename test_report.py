import unittest

from report import REPORT_DATE, build_report, load_tickets


class BaselineTests(unittest.TestCase):
    def test_summary(self):
        page = build_report(load_tickets(), REPORT_DATE)
        self.assertIn("6 tickets · 4 open · 2 closed", page)

    def test_report_date(self):
        page = build_report(load_tickets(), REPORT_DATE)
        self.assertIn("2026-05-14", page.split("</header>")[0])

    def test_all_tickets_in_input_order(self):
        tickets = load_tickets()
        page = build_report(tickets, REPORT_DATE)
        positions = [page.index(t["id"]) for t in tickets]
        self.assertEqual(positions, sorted(positions))
        for t in tickets:
            self.assertEqual(page.count(t["id"]), 1)


if __name__ == "__main__":
    unittest.main()
