import argparse

from google import genai
from google.genai import types

from src.config import ROOT, load_config
from src.experiment_runner import run_experiment
from src.prompt_builder import STRATEGIES

PAIRS = ("pair1", "pair2", "pair3")


def main():
    parser = argparse.ArgumentParser(description="Run the Assignment 1 Gemini experiment.")
    parser.add_argument("--pair", choices=PAIRS)
    parser.add_argument("--strategy", choices=STRATEGIES)
    args = parser.parse_args()
    pairs = (args.pair,) if args.pair else PAIRS
    strategies = (args.strategy,) if args.strategy else tuple(STRATEGIES)

    try:
        api_key, model = load_config()
    except ValueError as error:
        parser.exit(2, f"{error}\n")

    with genai.Client(api_key=api_key, http_options=types.HttpOptions(timeout=60000)) as client:
        output_dir, successes = run_experiment(client, model, ROOT / "results", pairs, strategies)
    total = len(pairs) * len(strategies)
    print(f"{successes}/{total} valid responses saved in {output_dir}")
    return 0 if successes == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
