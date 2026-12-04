import copy
import json
from pathlib import Path
import unittest

from compare import review


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.packet = json.loads(Path(__file__).with_name("synthetic-case.json").read_text())

    def test_adjudication_keeps_unresolved_and_originals(self):
        before = copy.deepcopy(self.packet)
        r = review(self.packet)
        key = "mismatch_changed_customer_order"
        self.assertEqual(r["disagreements"], [key])
        self.assertEqual(r["assessments"][key], {"status": "unresolved", "route": "adjudicated"})
        self.assertEqual(r["original_codings"], before["codings"])
        self.assertEqual(self.packet, before)

    def test_pending_disagreement_is_not_a_majority_answer(self):
        self.packet.pop("adjudication")
        r = review(self.packet)
        self.assertEqual(r["pending_review"], ["mismatch_changed_customer_order"])
        self.assertEqual(r["assessments"]["mismatch_changed_customer_order"]["status"], "unresolved")

    def test_same_coder_rejected(self):
        self.packet["codings"][1]["coder"] = self.packet["codings"][0]["coder"]
        with self.assertRaisesRegex(ValueError, "distinct coder"):
            review(self.packet)

    def test_adjudicator_cannot_be_one_of_the_coders(self):
        self.packet["adjudication"]["reviewer"] = "reviewer-a"
        with self.assertRaisesRegex(ValueError, "distinct from both"):
            review(self.packet)

    def test_adjudicator_cannot_rewrite_agreement(self):
        self.packet["adjudication"]["findings"]["mismatch_recorded"] = {
            "assessment": "unresolved", "sources": [], "reason": "Not an actual discrepancy."
        }
        with self.assertRaisesRegex(ValueError, "disagreement only"):
            review(self.packet)

    def test_unregistered_source_rejected(self):
        self.packet["codings"][0]["findings"]["mismatch_recorded"]["sources"] = ["not-registered"]
        with self.assertRaisesRegex(ValueError, "unknown or duplicate source"):
            review(self.packet)

    def test_decisive_rating_needs_named_source(self):
        self.packet["codings"][0]["findings"]["mismatch_recorded"]["sources"] = []
        with self.assertRaisesRegex(ValueError, "needs a source"):
            review(self.packet)

    def test_missing_question_is_not_silent_unknown(self):
        del self.packet["codings"][0]["findings"]["cause_established"]
        with self.assertRaisesRegex(ValueError, "every question"):
            review(self.packet)


if __name__ == "__main__":
    unittest.main()
