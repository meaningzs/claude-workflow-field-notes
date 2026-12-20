import copy
import json
from pathlib import Path
import unittest

from examples.validate_handoff import validate

ROOT = Path(__file__).resolve().parents[1]
VALID = json.loads((ROOT / "examples/valid_handoff.json").read_text())
INVALID = json.loads((ROOT / "examples/invalid_same_reviewer.json").read_text())


class HandoffGateTests(unittest.TestCase):
    def setUp(self):
        self.data = copy.deepcopy(VALID)

    def test_valid_independent_review(self):
        self.assertEqual(validate(self.data), [])

    def test_same_model_alias_rejected(self):
        self.assertIn("producer and reviewer must be independent", validate(INVALID))

    def test_stale_revision_rejected(self):
        self.data["artifact_revision"] = "artifact-v3"
        self.assertIn("review revision does not match artifact revision", validate(self.data))

    def test_failed_review_rejected(self):
        self.data["review"]["decision"] = "fail"
        self.assertIn("promotion requires a passing review", validate(self.data))

    def test_partial_criterion_review_rejected(self):
        self.data["review"]["fulfilled_criteria"].pop()
        self.assertIn("passing review must cover all required criteria", validate(self.data))

    def test_verified_without_receipt_rejected(self):
        self.data["status"] = "verified"
        self.data["publication_approved"] = True
        self.assertIn("verified status requires a receipt", validate(self.data))

    def test_wrong_receipt_destination_rejected(self):
        self.data.update(status="verified", publication_approved=True, receipt={
            "destination": "fictional-project/wrong",
            "artifact_revision": self.data["artifact_revision"],
            "receipt_id": "fake-receipt-1",
            "outcome": "verified",
        })
        self.assertIn("receipt destination mismatch", validate(self.data))

    def test_external_without_approval_rejected(self):
        self.data["status"] = "executing"
        self.assertIn("external action requires explicit approval", validate(self.data))

    def test_structurally_valid_synthetic_receipt(self):
        self.data.update(status="verified", publication_approved=True, receipt={
            "destination": self.data["destination"],
            "artifact_revision": self.data["artifact_revision"],
            "receipt_id": "fake-receipt-2",
            "outcome": "verified",
        })
        self.assertEqual(validate(self.data), [])

    def test_malformed_input_rejected(self):
        self.assertTrue(validate({"status": ["passed"], "acceptance_criteria": [None]}))
        self.assertTrue(validate(None))


if __name__ == "__main__":
    unittest.main()
