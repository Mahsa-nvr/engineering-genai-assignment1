from google.genai import types

from .config import TEMPERATURE
from .prompt_builder import CATEGORIES, FIELDS

SCHEMA = {
    "type": "object",
    "properties": {
        "conflicting_claim": {"type": "string"},
        "conflict_type": {"type": "string", "enum": list(CATEGORIES)},
        "explanation": {"type": "string"},
    },
    "required": list(FIELDS),
}


def request_prediction(client, model, system_prompt, user_prompt):
    response = client.models.generate_content(
        model=model,
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=TEMPERATURE,
            response_mime_type="application/json",
            response_json_schema=SCHEMA,
        ),
    )
    if not response.text:
        raise ValueError("Gemini returned no text.")
    return response.text
