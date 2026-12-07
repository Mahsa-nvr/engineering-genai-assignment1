import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock

from src.experiment_runner import run_experiment
from src.prompt_builder import STRATEGIES


PREDICTION = {
    "conflicting_claim": "The studies report different outcomes.",
    "conflict_type": "replication_failure",
    "explanation": "The follow-up did not reproduce the original finding.",
}


class ExperimentTests(unittest.TestCase):
    def test_writes_nine_results_and_holds_paper_input_constant(self):
        generate = Mock(return_value=SimpleNamespace(text=json.dumps(PREDICTION)))
        client = SimpleNamespace(models=SimpleNamespace(generate_content=generate))
        pairs = ("pair1", "pair2", "pair3")

        with TemporaryDirectory() as temp:
            run, successes = run_experiment(client, "test-model", Path(temp), pairs, STRATEGIES)

            self.assertEqual(successes, 9)
            self.assertEqual(
                {p.name for p in run.glob("*.json")},
                {f"{pair}_{strategy}.json" for pair in pairs for strategy in STRATEGIES},
            )
            for pair in pairs:
                records = [
                    json.loads((run / f"{pair}_{strategy}.json").read_text(encoding="utf-8"))
                    for strategy in STRATEGIES
                ]
                self.assertEqual(len({record["user_prompt"] for record in records}), 1)
                self.assertEqual(len({record["system_prompt"] for record in records}), 3)
                for record in records:
                    self.assertEqual(record["status"], "ok")
                    self.assertEqual(record["prediction"], PREDICTION)
        self.assertEqual(generate.call_count, 9)

    def test_keeps_invalid_raw_response_for_inspection(self):
        generate = Mock(return_value=SimpleNamespace(text="not JSON"))
        client = SimpleNamespace(models=SimpleNamespace(generate_content=generate))

        with TemporaryDirectory() as temp:
            run, successes = run_experiment(
                client, "test-model", Path(temp), ("pair1",), ("zero_shot",)
            )
            record = json.loads((run / "pair1_zero_shot.json").read_text(encoding="utf-8"))
        self.assertEqual(successes, 0)
        self.assertEqual(record["status"], "error")
        self.assertEqual(record["raw_response"], "not JSON")
        self.assertNotIn("prediction", record)
