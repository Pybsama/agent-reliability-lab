# Contributing to `agent-reliability-lab`

Contributions of new fault profiles, business-state invariants, Incident Museum cases, and Indic/Hinglish multi-turn scenarios are welcome!

## Quick Dev Setup

```bash
pip install --no-deps -e .
python -X warn_default_encoding -W error::EncodingWarning -W error::ResourceWarning -m unittest discover -s tests -v
```

## Good First Contributions

1. **New Incident Museum Entries (`INC-016+`):** Add an executable reproduction in `src/agent_reliability_lab/incidents.py` clearly tagged with `provenance="synthetic_reproduction"` or `"documented_failure_pattern"`, including both vulnerable failure mode and `--fixed` prevention.
2. **Additional Indian-Language & Regional Benchmark Cases (`src/agent_reliability_lab/indic.py`):** Expand beyond Hindi/Hinglish into Marathi, Tamil, Telugu, or Bengali numeric/date expressions with multi-turn corrections.
3. **Custom Business-State Invariants (`src/agent_reliability_lab/invariants.py`):** Add inventory locking, concurrent order modification, or currency-unit checks.
4. **Framework Adapters:** Wrap LangGraph, CrewAI, PydanticAI, or MCP stdio tool servers via `AgentCallback`.
