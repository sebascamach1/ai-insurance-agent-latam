import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sample_app"))
from mock_automation_engine import build_demo_task
from mock_lead_score import score_lead


class MockLeadScoreTests(unittest.TestCase):
    def test_hot_demo_lead(self):
        lead = {"name": "Cliente Demo", "budget_ready": True, "goal_defined": True, "requested_call": True, "recent_reply": True}
        self.assertEqual(score_lead(lead)["label"], "Hot")
        self.assertEqual(build_demo_task(lead)["action"], "Proponer una llamada demo")

    def test_cold_demo_lead(self):
        self.assertEqual(score_lead({})["label"], "Cold")


if __name__ == "__main__":
    unittest.main()
