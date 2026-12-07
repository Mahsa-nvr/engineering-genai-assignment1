from types import SimpleNamespace
import unittest
from unittest.mock import Mock

from src.config import TEMPERATURE
from src.llm_client import SCHEMA, request_prediction


class LlmClientTests(unittest.TestCase):
    def test_sends_expected_model_prompts_and_output_format(self):
        generate = Mock(return_value=SimpleNamespace(text='{"explanation":"example"}'))
        client = SimpleNamespace(models=SimpleNamespace(generate_content=generate))

        text = request_prediction(client, "test-model", "System instruction", "Paper evidence")

        generate.assert_called_once()
        request = generate.call_args.kwargs
        self.assertEqual(request["model"], "test-model")
        self.assertEqual(request["contents"], "Paper evidence")
        self.assertEqual(request["config"].system_instruction, "System instruction")
        self.assertEqual(request["config"].temperature, TEMPERATURE)
        self.assertEqual(request["config"].response_mime_type, "application/json")
        self.assertEqual(request["config"].response_json_schema, SCHEMA)
        self.assertEqual(text, '{"explanation":"example"}')

    def test_rejects_empty_response(self):
        generate = Mock(return_value=SimpleNamespace(text=None))
        client = SimpleNamespace(models=SimpleNamespace(generate_content=generate))
        with self.assertRaisesRegex(ValueError, "Gemini returned no text"):
            request_prediction(client, "test-model", "System instruction", "Paper evidence")
