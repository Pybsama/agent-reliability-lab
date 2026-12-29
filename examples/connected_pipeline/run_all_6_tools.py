"""Connected 6-Tool AI Quality Pipeline entrypoint delegating to the Order Management Assistant gate."""

from __future__ import annotations

import json
from pathlib import Path
import sys

GATE_DIR = Path(__file__).resolve().parents[1] / "order_assistant_gate"
if str(GATE_DIR) not in sys.path:
    sys.path.insert(0, str(GATE_DIR))

from run_gate import run_order_assistant_gate  # noqa: E402


def run_connected_pipeline() -> dict:
    """Execute both failing and remediated Order Management Assistant release candidates across all 6 tools."""
    return {
        "failing_candidate": run_order_assistant_gate("failing"),
        "remediated_candidate": run_order_assistant_gate("remediated"),
    }


if __name__ == "__main__":
    print(json.dumps(run_connected_pipeline(), indent=2))
