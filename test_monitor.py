import json
import sys
import tempfile
import unittest
from pathlib import Path

from install import install, START

sys.path.insert(0, str(Path(__file__).parent/"sprint-monitor"/"scripts"))
from monitor import run, views


class TestMonitor(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.item = dict(id="F1", title="Export", sprint="S2", build="partial",
                         verification="failed", start="2026-01-02")
        self.result = dict(verdict="failed", next="S2", reason="Timeout", test="Retry large export")
        self.data = dict(items=[self.item], sprints=[
            dict(id="S1", state="closed", committed=["F1"], results={"F1": self.result}),
            dict(id="S2", state="active", committed=["F1"])])

    def test_carryover(self):
        output = views(self.data)
        self.assertIn("0/1", output["dashboard.md"])
        self.assertIn("milestone", output["gantt.md"])

    def test_missing_next(self):
        del self.result["next"]
        self.assertRaises(ValueError, views, self.data)

    def test_duplicate(self):
        self.data["items"].append(self.item)
        self.assertRaises(ValueError, views, self.data)

    def test_cycle(self):
        self.item["depends"] = ["F1"]
        self.assertRaises(ValueError, views, self.data)

    def test_dates(self):
        self.item["end"] = "2025-12-31"
        self.assertRaises(ValueError, views, self.data)

    def test_evidence(self):
        self.item.update(build="implemented", verification="passed")
        self.assertRaises(ValueError, views, self.data)
        self.item.update(evidence=["run-2"], kpis=[dict(name="errors", target=0, actual=0,
                         verdict="passed", evidence=["run-2"])])
        self.assertIn("0/1", views(self.data)["dashboard.md"])
        self.item["kpis"][0]["verdict"] = "failed"
        self.assertRaises(ValueError, views, self.data)

    def test_stale(self):
        run(self.root, "init")
        self.assertRaises(FileExistsError, run, self.root, "init")
        (self.root/"ledger.json").write_text(json.dumps(self.data))
        run(self.root, "render")
        run(self.root, "check")
        (self.root/"dashboard.md").write_text("manual")
        self.assertRaises(ValueError, run, self.root, "check")
        self.assertRaises(ValueError, run, self.root, "render")

    def test_install(self):
        doc = self.root/"AGENTS.override.md"
        doc.write_bytes(b"# Ponytail\r\n")
        install(self.root, self.root)
        install(self.root, self.root)
        self.assertEqual(doc.read_text().count(START), 1)
        self.assertTrue(doc.read_bytes().startswith(b"# Ponytail\r\n"))
        self.assertEqual(len(list(self.root.glob("*.backup-*"))), 1)
        self.assertTrue((self.root/".agents/skills/sprint-monitor/SKILL.md").exists())

    def test_conflict(self):
        (self.root/"AGENTS.md").write_text(START)
        self.assertRaises(ValueError, install, self.root, self.root)


if __name__ == "__main__":
    unittest.main()
