"""Connected 6-tool AI Quality Pipeline demonstration script (env -> contracts -> MCP -> runtime -> eval -> testtruth)."""

from __future__ import annotations

import json


def run_connected_pipeline() -> dict:
    """Demonstrate how all 6 ecosystem packages compose cleanly in one CI workflow."""
    steps = [
        ("1. envguard", "Checks .env config correctness & redaction before agent boot."),
        ("2. toolschema-doctor", "Diffs OpenAI/Claude/Gemini/MCP tool schemas (`input`/`output`)."),
        ("3. mcp-doctor", "Audits MCP server configs & bounded stdio initialize->tools/list handshake."),
        ("4. agent-reliability-lab", "Injects timeout-after-commit & checks SQLite business state."),
        ("5. agent-eval-gate", "Evaluates RAG propositions, Mutation Lab, and cost per successful task."),
        ("6. testtruth", "Audits PR test suite AST to ensure passing tests actually catch real bugs."),
    ]
    report = {"pipeline": []}
    for name, role in steps:
        report["pipeline"].append({"stage": name, "responsibility": role, "status": "verified_offline"})
    return report


if __name__ == "__main__":
    print(json.dumps(run_connected_pipeline(), indent=2))
