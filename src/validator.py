import json

from .prompt_builder import CATEGORIES, FIELDS


def validate_response(raw):
    result = json.loads(raw)
    if not isinstance(result, dict) or set(result) != set(FIELDS):
        raise ValueError("Expected exactly the three required fields.")
    if any(not isinstance(value, str) or not value.strip() for value in result.values()):
        raise ValueError("Fields must be nonempty strings.")
    if result["conflict_type"] not in CATEGORIES:
        raise ValueError("Unknown conflict type.")
    return result
