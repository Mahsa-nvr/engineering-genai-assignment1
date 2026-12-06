from pathlib import Path

project_dir = Path(__file__).resolve().parent
inputs_dir = project_dir / "inputs"

paper_a = (inputs_dir / "pair1_a.txt").read_text(encoding="utf-8")
paper_b = (inputs_dir / "pair1_b.txt").read_text(encoding="utf-8")

prompt = f"""Identify the main scientific disagreement between the two papers.
Base your answer on the excerpts below.

Return only a JSON object with these three fields:
- conflicting_claim: the specific claim under dispute
- conflict_type: choose one of contradictory_results, methodological_disagreement,
  replication_failure, scope_mismatch, effect_size_disagreement, outdated_information
- explanation: explain the disagreement in two to four sentences

Paper A:
{paper_a}

Paper B:
{paper_b}
"""

print(prompt)