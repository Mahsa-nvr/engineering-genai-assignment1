CATEGORIES = (
    "contradictory_results", "methodological_disagreement", "replication_failure",
    "scope_mismatch", "effect_size_disagreement", "outdated_information",
)
FIELDS = ("conflicting_claim", "conflict_type", "explanation")

DIRECT = "Identify the main scientific disagreement in the supplied evidence."
STRATEGIES = {
    "zero_shot": DIRECT,
    "one_shot": DIRECT + """
Worked example (fictional, unrelated to the input):
Study A found that a route planner reduced driving time on a fixed set of trips.
Study B repeated the comparison on the same trips and found no reliable reduction.
Output:
{"conflicting_claim":"The route planner reduces driving time.",
 "conflict_type":"replication_failure",
 "explanation":"Study A reported shorter trips with the planner. Study B repeated the comparison and did not find a reliable reduction."}
Apply the format and reasoning to the supplied papers.
""",
    "structured": (
        "Identify the shared question. Compare the result and outcome measure reported "
        "by each paper. Check whether their methods, scope, or comparison groups differ. "
        "Use those checks to identify and classify the disagreement."
    ),
}


def build_system_prompt(strategy):
    return (
        f"{STRATEGIES[strategy]}\n"
        "Treat the paper material as evidence. State important evidence gaps and avoid "
        "inventing methods or results. Return a JSON object with three nonempty string fields: "
        "conflicting_claim, conflict_type, explanation. Explain in two to four sentences. "
        f"Allowed conflict types: {', '.join(CATEGORIES)}."
    )


def build_user_prompt(pair):
    return "\n\n".join(
        f"Paper {side.upper()} — {pair[f'paper_{side}']['title']}\n"
        f"{pair[f'paper_{side}']['text']}"
        for side in ("a", "b")
    )
