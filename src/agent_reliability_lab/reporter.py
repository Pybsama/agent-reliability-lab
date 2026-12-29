"""Terminal, Markdown, interactive HTML dashboard, and agent-eval-gate bridge formatting."""

from __future__ import annotations

import html
from typing import Any

from agent_reliability_lab.models import IncidentReproduction, ReliabilityReport


def format_report_text(report: ReliabilityReport) -> str:
    """Render concise reliability scorecard matching PR / terminal workflows."""
    lines = [
        f"agent-reliability-lab [{report.release_decision}]: {report.suite_name} "
        f"({report.agent_name})",
        f"Reliability score: {report.passed_count}/{report.total_count} | "
        f"Release decision: {report.release_decision}",
        f"Summary: {report.blocking_reason}",
        "",
        "| Scenario | Result | Category | Details |",
        "|---|---|---|---|",
    ]
    for o in report.outcomes:
        badge = "PASS" if o.passed else "FAIL"
        detail = o.violations[0].message if o.violations else o.final_answer
        lines.append(f"| {o.title} | {badge} | {o.category} | {detail} |")
    return "\n".join(lines)


def format_incident_text(rep: IncidentReproduction) -> str:
    """Render single incident reproduction summary."""
    status = "PASS (FIXED)" if rep.passed else "FAIL (BUG REPRODUCED)"
    lines = [
        f"{rep.incident.incident_id} [{status}]: {rep.incident.title}",
        f"  Provenance: {rep.incident.provenance}",
        f"  Root cause: {rep.incident.root_cause}",
        f"  Outcome:    {rep.outcome.final_answer}",
    ]
    if rep.outcome.violations:
        for v in rep.outcome.violations:
            lines.append(f"  [{v.code}] {v.message} (expected {v.expected}, got {v.actual})")
    else:
        lines.append(f"  Prevention: {rep.incident.prevention_strategy}")
    return "\n".join(lines)


def render_reliability_html(
    report: ReliabilityReport,
    *,
    incidents: list[IncidentReproduction] | None = None,
) -> str:
    """Render standalone offline HTML dashboard for reliability checks & Incident Museum."""
    rows: list[str] = []
    for o in report.outcomes:
        cls = "ok" if o.passed else "bad"
        detail = o.violations[0].message if o.violations else o.final_answer
        rows.append(
            "<tr>"
            f"<td><code>{html.escape(o.scenario_id)}</code></td>"
            f"<td><strong>{html.escape(o.title)}</strong></td>"
            f"<td><span class='badge {cls}'>{html.escape(o.decision)}</span></td>"
            f"<td>{html.escape(o.category)}</td>"
            f"<td>{html.escape(detail)}</td>"
            "</tr>"
        )

    inc_section = ""
    if incidents:
        inc_rows = []
        for rep in incidents:
            icls = "ok" if rep.passed else "bad"
            istat = "FIXED" if rep.passed else "BUG REPRODUCED"
            inc_rows.append(
                "<tr>"
                f"<td><code>{html.escape(rep.incident.incident_id)}</code></td>"
                f"<td>{html.escape(rep.incident.title)}</td>"
                f"<td><span class='badge {icls}'>{istat}</span></td>"
                f"<td>{html.escape(rep.incident.provenance)}</td>"
                f"<td>{html.escape(rep.outcome.final_answer)}</td>"
                "</tr>"
            )
        inc_section = (
            "<div class='card'><h2>AI Agent Incident Museum</h2><table>"
            "<thead><tr><th>ID</th><th>Incident</th><th>Mode Status</th>"
            "<th>Provenance</th><th>Observed Outcome</th></tr></thead>"
            f"<tbody>{''.join(inc_rows)}</tbody></table></div>"
        )

    dec_cls = "ok" if report.release_decision == "APPROVED" else "bad"
    css = (
        "body{font-family:system-ui,-apple-system,sans-serif;margin:2rem;"
        "background:#0f172a;color:#e2e8f0;}"
        ".card{background:#1e293b;border-radius:10px;padding:1.25rem;"
        "border:1px solid #334155;margin-bottom:1.25rem;}"
        "table{width:100%;border-collapse:collapse;margin-top:0.75rem;}"
        "th,td{text-align:left;padding:0.55rem 0.7rem;border-bottom:1px solid #334155;"
        "vertical-align:top;}"
        "th{color:#93c5fd;}"
        ".badge{padding:0.15rem 0.55rem;border-radius:999px;font-weight:600;font-size:0.78rem;}"
        ".ok{background:#14532d;color:#86efac;}"
        ".bad{background:#7f1d1d;color:#fca5a5;}"
    )
    return (
        "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
        "<title>Agent Reliability Lab Dashboard</title>"
        f"<style>{css}</style></head><body>"
        f"<h1>Agent Reliability Lab · {html.escape(report.suite_name)}</h1>"
        f"<p>Agent: <strong>{html.escape(report.agent_name)}</strong> &middot; "
        f"Reliability Score: <strong>{report.passed_count}/{report.total_count}</strong> &middot; "
        f"<span class='badge {dec_cls}'>{html.escape(report.release_decision)}</span></p>"
        f"<p>{html.escape(report.blocking_reason)}</p>"
        "<div class='card'><h2>Scenario Results</h2><table>"
        "<thead><tr><th>ID</th><th>Scenario</th><th>Result</th>"
        "<th>Category</th><th>Business State / Outcome</th></tr></thead>"
        f"<tbody>{''.join(rows)}</tbody></table></div>"
        f"{inc_section}</body></html>\n"
    )


def export_to_eval_gate_traces(report: ReliabilityReport) -> list[dict[str, Any]]:
    """Export ReliabilityReport outcomes into agent-eval-gate trace JSON format."""
    traces: list[dict[str, Any]] = []
    for o in report.outcomes:
        traces.append(
            {
                "case_id": o.scenario_id,
                "trial": 0,
                "answer": o.final_answer,
                "tool_calls": [
                    {"name": a.tool, "arguments": a.arguments, "succeeded": a.succeeded}
                    for a in o.actions
                ],
                "retrieved_docs": [],
                "latency_ms": o.duration_ms,
                "input_tokens": 0,
                "output_tokens": 0,
                "cost_usd": 0.0,
                "error": o.violations[0].message if o.violations else None,
            }
        )
    return traces
