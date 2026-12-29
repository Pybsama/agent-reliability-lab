# Connected 6-Tool Quality Gate: Order Management Assistant

This offline release-gate pipeline connects all six repositories in one executable workflow with **zero paid API keys**:

| Stage | Tool | Injected Defect (`failing`) | Triggered Detectors | Remediation Verified (`remediated`) |
|---|---|---|---|---|
| 1 | [`envguard`](https://github.com/anjalisrgi/envguard) | Missing `ORDER_LEDGER_SIGNING_KEY`, out-of-range port `70000`, hardcoded credential | `SCHEMA_MISSING_REQUIRED`, `SCHEMA_INVALID_TYPE`, `SECRET_ANTHROPIC_KEY` (redacted) | Typed `.env` matches `order_assistant.env.schema.yaml` |
| 2 | [`mcp-doctor`](https://github.com/anjalisrgi/mcp-doctor) | Unpinned `@latest`, literal key in `.mcp.json`, missing isolated required env | `MCP003`, `MCP004`, `MCP008` | Pinned command, isolated live stdio handshake passes |
| 3 | [`toolschema-doctor`](https://github.com/anjalisrgi/toolschema-doctor) | Narrowed `amount_inr.maximum`, dropped enum value, new required `supervisor_code` | `TSD103`, `TSD105` | Widened `amount_inr` & optional `supervisor_code` |
| 4 | [`agent-reliability-lab`](https://github.com/anjalisrgi/agent-reliability-lab) | `timeout_after_commit` retried twice + missing human approval gate | `ARL001`–`ARL004`, `INC001` (`Rs 10,000` duplicate write) | Idempotency key + approval check (`1` refund row `Rs 5,000`) |
| 5 | [`agent-eval-gate`](https://github.com/anjalisrgi/agent-eval-gate) | Expired doc, ungrounded 90-day rebate claim, retry cost explosion | `AEG003`–`AEG012`, `AEG015` | Grounded against active 30-day SOP within cost & p95 budgets |
| 6 | [`testtruth`](https://github.com/anjalisrgi/testtruth) | PR weakens exact `amount == 5000` & drops `status == 'REFUNDED'` to `is not None` | `TT002`, `TT101`, `TT102` | Exact business assertions restored |

## Run Locally

```bash
python examples/order_assistant_gate/run_gate.py --candidate both --html gate_report.html
```
