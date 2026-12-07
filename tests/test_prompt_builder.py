import unittest

from src.prompt_builder import STRATEGIES, FIELDS, build_system_prompt


class PromptTests(unittest.TestCase):
    def test_strategies_build_distinct_instructions(self):
        prompts = {name: build_system_prompt(name) for name in STRATEGIES}
        self.assertEqual(set(prompts), {"zero_shot", "one_shot", "structured"})
        self.assertEqual(len(set(prompts.values())), 3)
        self.assertIn("Worked example", prompts["one_shot"])
        self.assertNotIn("Worked example", prompts["zero_shot"])
        for prompt in prompts.values():
            for field in FIELDS:
                self.assertIn(field, prompt)
