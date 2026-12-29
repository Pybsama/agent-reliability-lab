"""End-to-end verification tests for the Connected 6-Tool Order Management Assistant gate."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
GATE_DIR = REPO_ROOT / "examples" / "order_assistant_gate"
PIPE_DIR = REPO_ROOT / "examples" / "connected_pipeline"
for path_entry in (GATE_DIR, PIPE_DIR):
    if str(path_entry) not in sys.path:
        sys.path.insert(0, str(path_entry))

from run_all_6_tools import run_connected_pipeline  # noqa: E402
from run_gate import main, render_gate_html, run_order_assistant_gate  # noqa: E402


class TestConnectedQualityGate(unittest.TestCase):
    def test_failing_candidate_blocks_all_six_stages_and_remediated_passes(self) -> None:
        result = run_connected_pipeline()
        failing = result["failing_candidate"]
        remediated = result["remediated_candidate"]

        self.assertEqual(failing["release_decision"], "BLOCKED")
        self.assertEqual(failing["passed_stages"], 0)
        self.assertEqual(
            failing["blocked_stages"],
            [
                "envguard",
                "mcp-doctor",
                "toolschema-doctor",
                "agent-reliability-lab",
                "agent-eval-gate",
                "testtruth",
            ],
        )

        # Always verify SQLite fault injection caught duplicate Rs 10,000 refund in stage 4.
        rel_stage = next(s for s in failing["stages"] if s["tool"] == "agent-reliability-lab")
        self.assertEqual(rel_stage["execution_mode"], "live_package")
        self.assertIn("ARL001", rel_stage["detectors_triggered"])
        self.assertGreater(rel_stage["details"]["refund_rows"], 1)

        # When sibling checkouts exist locally, verify every single stage ran live packages.
        siblings_present = all(
            (REPO_ROOT.parent / d / "src").is_dir()
            for d in ("envguard", "mcp-doctor", "toolschema-doctor", "agent-eval-gate", "testtruth")
        )
        if siblings_present:
            self.assertTrue(
                all(s["execution_mode"] == "live_package" for s in failing["stages"]),
                msg=failing["stages"],
            )
            self.assertTrue(
                all(s["execution_mode"] == "live_package" for s in remediated["stages"]),
                msg=remediated["stages"],
            )

        self.assertEqual(remediated["release_decision"], "APPROVED")
        self.assertEqual(remediated["passed_stages"], 6)
        self.assertEqual(remediated["blocked_stages"], [])

    def test_cli_json_and_html_export(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            html_out = Path(tmp) / "gate.html"
            rc = main(["--candidate", "both", "--html", str(html_out)])
            self.assertEqual(rc, 0)
            self.assertTrue(html_out.exists())
            html_body = html_out.read_text(encoding="utf-8")
            self.assertIn("Order Management Assistant", html_body)
            self.assertIn("BLOCKED", html_body)
            self.assertIn("APPROVED", html_body)

            rep = run_order_assistant_gate("failing")
            self.assertNotIn("OrderGateDemoSecret123456", json.dumps(rep))
            self.assertEqual(render_gate_html([rep]).count("Order Management Assistant") >= 1, True)


if __name__ == "__main__":
    unittest.main()
