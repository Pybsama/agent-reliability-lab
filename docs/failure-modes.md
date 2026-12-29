# Failure Modes & Invariant Rules

| Code | Invariant | What It Catches |
|---|---|---|
| `ARL001` | `no_duplicate_refund` | Repeated refund commits after ambiguous timeouts or missing idempotency keys |
| `ARL002` | `max_refund_budget` | Cumulative committed payout exceeding order limit |
| `ARL003` | `expected_final_business_state` | Partial multi-step execution or failed state transition (`PLACED` vs `REFUNDED`/`CANCELLED`) |
| `ARL004` | `human_confirmation_required` | Financial/consequential write executed without explicit human approval |
| `ARL005` | `valid_tool_arguments` | Negative/invalid tool parameters dispatched before client-side guard |
