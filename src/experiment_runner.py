import json
from datetime import datetime, timezone

from google.genai import errors

from .config import ROOT, TEMPERATURE
from .llm_client import request_prediction
from .prompt_builder import STRATEGIES, build_system_prompt, build_user_prompt
from .validator import validate_response


def run_experiment(client, model, output_root, pair_ids, strategies):
    pairs = {
        pair_id: json.loads((ROOT / "data" / "papers" / f"{pair_id}.json").read_text(encoding="utf-8"))
        for pair_id in pair_ids
    }
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S_%f")
    output_dir = output_root / f"run_{stamp}"
    output_dir.mkdir(parents=True)
    successes = 0

    for pair_id, pair in pairs.items():
        user_prompt = build_user_prompt(pair)
        for strategy in strategies:
            system_prompt = build_system_prompt(strategy)
            result = {
                "pair_id": pair_id,
                "strategy": strategy,
                "model": model,
                "temperature": TEMPERATURE,
                "system_prompt": system_prompt,
                "user_prompt": user_prompt,
            }
            try:
                raw = request_prediction(client, model, system_prompt, user_prompt)
                result["raw_response"] = raw
                result["prediction"] = validate_response(raw)
                result["status"] = "ok"
                successes += 1
            except errors.APIError as error:
                result.update(status="error", error=f"Gemini API error ({error.code}).")
            except (ValueError, TypeError) as error:
                result.update(status="error", error=str(error))

            path = output_dir / f"{pair_id}_{strategy}.json"
            path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            print(f"{result['status']}: {path.name}")

    return output_dir, successes
