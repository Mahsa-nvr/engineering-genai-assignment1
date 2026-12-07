# Assignment 1 · Detecting Scientific Conflicts with Prompting

This project compares three prompting strategies on three scientific paper pairs using the Gemini API. Each pair has a reference label with evidence from both papers. The model receives only the paper inputs, while the reference labels are used for manual evaluation.

## Paper pairs

| Pair | Research question | Reference conflict |
|---|---|---|
| 1 | Does power posing increase financial risk-taking? | Replication failure |
| 2 | How does GPT-4 Turbo performance on full SWE-bench differ between retrieval and interactive agent setups? | Methodological disagreement |
| 3 | Should conceptual instruction on mathematical equivalence precede or follow problem solving? | Contradictory results across instructional designs |

Pair 2 reports results under two system setups. Its comparison provides limited evidence about the effect of any single system component.

## Setup on Windows

Run these commands from the repository root in CMD. They use the project environment's Python directly.

```cmd
uv venv --python 3.12 .venv
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
copy .env.example .env
```

Open `.env` and set `GEMINI_API_KEY` to your own key from [Google AI Studio](https://aistudio.google.com/apikey). Keep `.env` off GitHub. The checked-in example contains an empty value. The default experiment model is `gemini-3.5-flash-lite`. If your account requires a different available model, set `GEMINI_MODEL` before running the entire experiment.

On macOS or Linux, replace `.venv\Scripts\python.exe` with `.venv/bin/python` and use `cp .env.example .env`.

## Run the experiment

Optional single-request check:

```cmd
.venv\Scripts\python.exe main.py --pair pair1 --strategy zero_shot
```

Run all nine combinations:

```cmd
.venv\Scripts\python.exe main.py
```

A complete successful run prints `9/9 valid responses`. Every invocation gets a new directory under `results/`. Use the directory from the full run for evaluation. Each JSON records the model, temperature, prompts, raw model response when available, parsed prediction or error, and status. If the full run reports an error, inspect the affected row and resolve the API or output issue before choosing a complete run.

## Prompting strategies

| Strategy | What the model receives |
|---|---|
| Zero-shot | A direct conflict-identification instruction |
| One-shot | The direct instruction and one fictional worked example |
| Structured | A procedure for comparing the shared question, findings and methods |

The supplied text is identical across the three strategies for each pair. The model, temperature (0.0), and JSON output schema are held fixed. The output fields are `conflicting_claim`, `conflict_type`, and `explanation`. Identical settings support replication, with individual responses potentially varying across runs.

## Repository layout

| Path | Purpose |
|---|---|
| `main.py` | Command-line entry point |
| `src/config.py` | Environment configuration and shared model settings |
| `src/prompt_builder.py` | Three strategies and paper input formatting |
| `src/llm_client.py` | Gemini request and JSON response schema |
| `src/validator.py` | Output validation |
| `src/experiment_runner.py` | Runs combinations and writes JSON files |
| `data/gold_labels/` | Paper citations, DOI or URL, evidence, and reference labels |
| `data/papers/` | Short source excerpts and selected results supplied to the model |
| `results/` | Created at runtime |
| `evaluation_template.csv` | Blank rubric for the nine outputs |

## Evidence and evaluation

The prompts use short evidence selections, including selected table results, to keep the tested finding specific to each pair. The source locations and bibliography are in the matching gold labels. The excerpts include Carney and Ranehill's results, SWE-bench Table 5 and SWE-agent Table 1, and results from the two mathematics studies. These inputs are suitable for an evidence-based prompting comparison. They do not measure performance from abstracts alone.

Use `evaluation_template.csv` to compare each prediction with the corresponding gold label. Mark conflict type and claim as correct or incorrect. Score explanation quality from 1 (wrong) to 5 (as good as the reference). Include the prompts, results table, one actual model failure and its likely cause, and a discussion of what evidence abstracts omit in the report. Record your AI assistance accurately. ChatGPT/Codex assisted in developing this Gemini implementation and its documentation.

**Run status:** The code path was tested with a simulated response. Actual Gemini outputs and evaluation require an authenticated run. The earlier Qwen results belong to a separate experiment.
