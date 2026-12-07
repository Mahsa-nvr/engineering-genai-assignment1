import json
import unittest

from src.validator import validate_response


PREDICTION = {
    "conflicting_claim": "The studies report different outcomes.",
    "conflict_type": "replication_failure",
    "explanation": "The follow-up did not reproduce the original finding.",
}


class ValidatorTests(unittest.TestCase):
    def test_accepts_valid_response(self):
        self.assertEqual(validate_response(json.dumps(PREDICTION)), PREDICTION)

    def test_rejects_malformed_or_invalid_response(self):
        for raw in (
            "not JSON",
            "[]",
            json.dumps({"explanation": "Missing fields."}),
            json.dumps({**PREDICTION, "conflict_type": "unknown"}),
            json.dumps({**PREDICTION, "explanation": " "}),
        ):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    validate_response(raw)
