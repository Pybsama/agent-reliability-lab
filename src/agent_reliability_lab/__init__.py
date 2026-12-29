"""agent-reliability-lab: fault injection, state invariants, Incident Museum & Hinglish suite."""

from agent_reliability_lab._version import __version__
from agent_reliability_lab.incidents import INCIDENT_CATALOG, reproduce_incident
from agent_reliability_lab.indic import builtin_indic_scenarios, parse_indian_number, run_indic_suite
from agent_reliability_lab.integrations import (
    OllamaAgentAdapter,
    assert_outcome_reliable,
    export_otel_spans,
)
from agent_reliability_lab.invariants import builtin_core_scenarios, evaluate_invariants, load_scenarios
from agent_reliability_lab.models import (
    IncidentRecord,
    IncidentReproduction,
    InvariantViolation,
    ReliabilityReport,
    ScenarioOutcome,
    ScenarioSpec,
    ToolAction,
)
from agent_reliability_lab.reporter import (
    export_to_eval_gate_traces,
    format_incident_text,
    format_report_text,
    render_reliability_html,
)
from agent_reliability_lab.runner import run_scenario, run_suite
from agent_reliability_lab.simulator import FaultInjectingToolServer, run_naive_agent, run_resilient_agent
from agent_reliability_lab.state_store import BusinessStateStore

__all__ = [
    "BusinessStateStore",
    "FaultInjectingToolServer",
    "INCIDENT_CATALOG",
    "IncidentRecord",
    "IncidentReproduction",
    "InvariantViolation",
    "OllamaAgentAdapter",
    "ReliabilityReport",
    "ScenarioOutcome",
    "ScenarioSpec",
    "ToolAction",
    "__version__",
    "assert_outcome_reliable",
    "builtin_core_scenarios",
    "builtin_indic_scenarios",
    "evaluate_invariants",
    "export_otel_spans",
    "export_to_eval_gate_traces",
    "format_incident_text",
    "format_report_text",
    "load_scenarios",
    "parse_indian_number",
    "render_reliability_html",
    "reproduce_incident",
    "run_indic_suite",
    "run_naive_agent",
    "run_resilient_agent",
    "run_scenario",
    "run_suite",
]
