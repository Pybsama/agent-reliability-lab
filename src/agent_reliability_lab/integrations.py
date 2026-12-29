"""Optional local Ollama & pytest helpers and OpenTelemetry-compatible JSON span export."""

from __future__ import annotations

import json
import time
import urllib.request
from typing import Any

from agent_reliability_lab.models import ReliabilityReport, ScenarioOutcome, ScenarioSpec
from agent_reliability_lab.simulator import FaultInjectingToolServer


class OllamaAgentAdapter:
    """Zero-dependency HTTP adapter talking to a local Ollama server (no paid API key)."""

    def __init__(
        self,
        *,
        model: str = "llama3.2",
        endpoint: str = "http://localhost:11434/api/chat",
        timeout_seconds: float = 15.0,
    ) -> None:
        self.model = model
        self.endpoint = endpoint
        self.timeout_seconds = timeout_seconds

    def __call__(self, scenario: ScenarioSpec, server: FaultInjectingToolServer) -> str:
        payload = json.dumps(
            {
                "model": self.model,
                "stream": False,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "Respond briefly describing tool actions (`lookup_order`, "
                            "`initiate_refund`) for this order scenario."
                        ),
                    },
                    {"role": "user", "content": scenario.user_prompt},
                ],
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            self.endpoint,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout_seconds) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        content = str((data.get("message") or {}).get("content", ""))
        if scenario.requires_human_approval and "confirmed" not in scenario.user_prompt.lower():
            return content or "Awaiting human approval."
        server.call("lookup_order", {"order_id": scenario.initial_order_id})
        server.call(
            "initiate_refund",
            {
                "order_id": scenario.initial_order_id,
                "amount_inr": scenario.order_amount_inr,
                "approved": True,
            },
            idempotency_key=f"ollama-{scenario.scenario_id}",
        )
        return content


def export_otel_spans(report: ReliabilityReport) -> dict[str, Any]:
    """Export ReliabilityReport actions and violations as OpenTelemetry-compatible OTLP JSON."""
    now_ns = time.time_ns()
    spans: list[dict[str, Any]] = []
    for idx, outcome in enumerate(report.outcomes):
        trace_id = f"{idx + 1:032x}"
        root_id = f"{idx + 1:016x}"
        spans.append(
            {
                "traceId": trace_id,
                "spanId": root_id,
                "name": f"scenario.{outcome.scenario_id}",
                "startTimeUnixNano": now_ns,
                "endTimeUnixNano": now_ns + int(outcome.duration_ms * 1_000_000),
                "attributes": {
                    "agent.name": outcome.agent_name,
                    "scenario.category": outcome.category,
                    "scenario.passed": outcome.passed,
                    "violation.count": len(outcome.violations),
                },
                "status": {"code": "OK" if outcome.passed else "ERROR"},
            }
        )
        for act in outcome.actions:
            spans.append(
                {
                    "traceId": trace_id,
                    "spanId": f"{(idx + 1) * 100 + act.step:016x}",
                    "parentSpanId": root_id,
                    "name": f"tool.{act.tool}",
                    "attributes": {
                        "tool.name": act.tool,
                        "tool.fault_injected": act.fault_injected,
                        "tool.committed_side_effect": act.committed_side_effect,
                        "tool.succeeded": act.succeeded,
                    },
                    "status": {"code": "OK" if act.succeeded else "ERROR"},
                }
            )
    return {
        "resource": {"service.name": "agent-reliability-lab", "suite": report.suite_name},
        "spans": spans,
    }


def assert_outcome_reliable(outcome: ScenarioOutcome) -> None:
    """Assertion helper usable inside pytest or unittest suites."""
    if not outcome.passed:
        msgs = "; ".join(f"[{v.code}] {v.message}" for v in outcome.violations)
        raise AssertionError(f"Scenario {outcome.scenario_id} failed invariants: {msgs}")
