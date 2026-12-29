# Changelog

## [0.1.0] - 2026-12-29

### Added
- **Fault-Injecting Tool Server & SQLite Business State Store (`simulator.py`, `state_store.py`)**: deterministic fault injection for timeout-after-commit, timeout-before-commit, HTTP 429 rate limits, malformed JSON responses, stale cache reads, and partial multi-step failures verified against persisted SQLite tables.
- **Business-State Invariant Engine (`invariants.py`, `runner.py`)**: detects duplicate financial refunds (`ARL001`), budget overruns (`ARL002`), state inconsistency (`ARL003`), approval policy bypasses (`ARL004`), and unvalidated tool arguments (`ARL005`).
- **AI Agent Incident Museum (`incidents.py`)**: 15 reproducible executable incidents (`INC-001`–`INC-015`) with `agentlab reproduce <ID> [--fixed]` side-by-side verification and explicit provenance classification.
- **Indic / Hinglish Reliability Suite (`indic.py`)**: 36 multi-turn Hindi, Hinglish, and Roman-Hindi scenarios testing post-verbal negation (`mat karna`), Indian magnitudes (`lakh`/`crore`/`hazaar`), relative dates (`kal`/`parso`), mid-turn corrections, ambiguity clarification, and approval gates.
- **CLI (`agentlab`), HTML dashboard (`reporter.py`), and `agent-eval-gate` trace export bridge (`export_to_eval_gate_traces`)**.
