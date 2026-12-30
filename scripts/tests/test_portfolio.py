"""Local portfolio reader contract checks."""
from datetime import date
import json
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory
import unittest

reader = runpy.run_path(str(Path(__file__).resolve().parents[1] / "homelab-portfolio"))
today = date(2026, 12, 19)


class Portfolio(unittest.TestCase):
    def setUp(self):
        self.data = dict(schema=1, owner="homelab-docs", project="sample",
                         status="in-progress", next_action="W-001",
                         last_reconciled="2026-12-18", blocked_by=["hold"],
                         decisions=["pending"], reviews=[dict(task="W-001", due="2026-12-18")])

    def ledger(self, **changes):
        return ("## Current position\n\nReview\n\n## Next action\n\nW-001 assess\n\n"
                "## Portfolio\n\n```json\n" + json.dumps(self.data | changes) + "\n```\n")

    def test_reject_bad_state(self):
        for case in [dict(schema=True), dict(schema=2), dict(status="resolved"),
                     dict(owner="other"), dict(next_action="W-002"),
                     dict(last_reconciled="2026-02-31"), dict(reviews=[1]),
                     dict(decisions="yes"), dict(extra=True)]:
            with self.subTest(case=case), self.assertRaises(ValueError):
                reader["read"](self.ledger(**case), "homelab-docs", today)

    def test_timed_handoff(self):
        review = dict(task="W-001", due="2026-12-17", resume="2026-12-20T07:15-06:00",
                      kind="review", reminder="verified", owner="Aaron", step="Read charts",
                      evidence="Retained history", deadline="2026-12-21T03:19-06:00")

        def view(name, **changes):
            rows = reader["read"](self.ledger(reviews=[review | changes]), "homelab-docs", today)
            return list(reader["review_rows"](rows["reviews"], name, today))

        for name in ("upcoming", "retention", "overdue"):
            self.assertTrue(view(name))
        self.assertFalse(view("attendance"))
        self.assertFalse(view("reminders"))
        self.assertTrue(view("reminders", reminder="manual"))
        self.assertTrue(view("attendance", kind="observation", resume="2026-12-20T03:05-06:00"))
        for bad in (dict(resume="2026-12-20T03:05-06:00"), dict(resume="2026-12-20T07:15-05:00"),
                    dict(resume="2027-03-14T02:15-06:00"), dict(deadline="2026-12-20T07:00-06:00"),
                    dict(kind="intervention", deadline=None), dict(reminder="sent"), dict(extra=True)):
            with self.assertRaises(ValueError):
                view("upcoming", **bad)
        with self.assertRaises(ValueError):
            reader["read"](self.ledger(reviews=[review, review]), "homelab-docs", today)

    def test_elapsed_chicago_review(self):
        rows = reader["review_rows"]
        slot = dict(task="W-040", due="2026-12-22", resume="2026-12-22T08:15-06:00",
                    kind="review", reminder="verified", owner="Aaron", step="Review",
                    evidence="Journal", deadline=None)
        for minute in ("14", "15", "16"):
            now = reader["instant"]("2026-12-22T08:" + minute + "-06:00")
            self.assertEqual(bool(list(rows([slot], "overdue", now.date(), now))), minute != "14")
            self.assertEqual(bool(list(rows([slot], "upcoming", now.date(), now))), minute == "14")
        self.assertFalse(list(rows([dict(task="W-001", due=slot["due"])], "overdue", now.date(), now)))
        moved = slot | dict(due="2026-12-21", resume="2026-12-22T09:00-06:00")
        self.assertTrue(list(rows([moved], "overdue", now.date(), now)))
        self.assertTrue(list(rows([moved], "upcoming", now.date(), now)))

    def test_nautobot_is_a_full_project(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            index = root / "homelab-docs/portfolio/README.md"
            index.parent.mkdir(parents=True)
            header = "## Change records by owner\n### homelab-server-configs\n"
            path = root / reader["NAUTOBOT"]
            path.parent.mkdir(parents=True)
            path.write_text(self.ledger(owner="homelab-server-configs", project="nautobot"))
            index.write_text(header)
            self.assertTrue(reader["report"](root, "audit", today)["errors"])
            index.write_text(header + "- [Nautobot](../../" + reader["NAUTOBOT"] + ")\n")
            for view in ("status", "next", "blocked", "decisions", "overdue"):
                result = reader["report"](root, view, today)
                self.assertFalse(result["errors"])
                self.assertEqual([row["project"] for row in result["records"]],
                                 ["homelab-server-configs/nautobot"])
            path.write_text("## Portfolio reviews\n\n```json\n[]\n```\n")
            self.assertTrue(reader["report"](root, "audit", today)["errors"])

    def test_native_review(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            index = root / "homelab-docs/portfolio/README.md"
            index.parent.mkdir(parents=True)
            index.write_text("## Change records by owner\n### homelab-ntp\n- [Sample](../../homelab-ntp/changes/sample/WORK.md)\n")
            ledger = root / "homelab-ntp/changes/sample/WORK.md"
            ledger.parent.mkdir(parents=True)
            ledger.write_text(self.ledger(owner="homelab-ntp", reviews=[]))
            path = root / "homelab-ntp/ntpsec/docs/PRODUCTION-READINESS.md"
            path.parent.mkdir(parents=True)
            data = json.dumps([dict(task="OBS-05", due="2026-12-18")])
            path.write_text("OBS-05\n## Portfolio reviews\n\n```json\n" + data + "\n```\n")
            result = reader["report"](root, "overdue", today)
            self.assertFalse(result["errors"])
            self.assertEqual(len(result["records"]), 1)
            path.write_text("OBS-05")
            self.assertTrue(reader["report"](root, "audit", today)["errors"])

    def test_legacy_and_duplicates(self):
        self.assertIsNone(reader["read"]("# Old", "owner", today))
        with self.assertRaises(ValueError):
            reader["read"](self.ledger().replace('{"schema"', '{"schema":1,"schema"'),
                           "homelab-docs", today)

    def test_membership_and_lifecycle(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            index = root / "homelab-docs/portfolio/README.md"
            index.parent.mkdir(parents=True)
            for owner in ("studio", "homelab-unregistered"):
                for slug in ("shared", "private"):
                    path = root / owner / "changes" / slug / "WORK.md"
                    path.parent.mkdir(parents=True)
                    path.write_text(self.ledger(owner=owner, project=slug, status="deferred"))
            header = "## Change records by owner\n### studio (selected)\n"
            link = "- [Shared](../../studio/changes/shared/WORK.md)\n"
            index.write_text(header + link)
            def view(name):
                return reader["report"](root, name, today)
            self.assertFalse(view("audit")["errors"])
            self.assertEqual(view("status")["checked"], 1)
            self.assertFalse(view("next")["records"])
            self.assertEqual(len(view("overdue")["records"]), 1)
            for invalid in (header + link * 2, header + link.replace("studio/", "other/"),
                            header.replace(" (selected)", "") + link):
                index.write_text(invalid)
                self.assertTrue(view("audit")["errors"])
            closed = self.ledger(status="resolved", next_action=None, reviews=[],
                                 decisions=[], blocked_by=[]).replace("W-001 assess", "None")
            self.assertIsNone(reader["read"](closed, "homelab-docs", today)["next_action"])

    def test_views_and_index(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            index = root / "homelab-docs/portfolio/README.md"
            path = root / "homelab-docs/changes/sample/WORK.md"
            for file in (path, index):
                file.parent.mkdir(parents=True)
            path.write_text(self.ledger())
            index.write_text("## Change records by owner\n### homelab-docs\n- [Sample](../changes/sample/WORK.md)")
            for view in ("status", "next", "blocked", "overdue", "decisions", "audit"):
                result = reader["report"](root, view, today)
                self.assertFalse(result["errors"])
                self.assertEqual(len(result["records"]), int(view != "audit"))
            self.assertEqual(path.read_text(), self.ledger())
            self.assertFalse(reader["report"](root, "overdue", date(2026, 12, 18))["records"])
            path.write_text("# Undispositioned")
            gap = reader["report"](root, "audit", today)
            self.assertEqual(gap["legacy"], [str(path.relative_to(root))])
            self.assertTrue(gap["errors"])
            path.write_text(self.ledger())
            index.write_text("")
            self.assertTrue(reader["report"](root, "audit", today)["errors"])


if __name__ == "__main__":
    unittest.main()
