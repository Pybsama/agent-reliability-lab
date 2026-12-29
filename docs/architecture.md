# Architecture

```mermaid
flowchart LR
    SC["Scenario YAML / Builtins / Incident Museum / Indic Suite"] --> RUN["runner.py (Scenario Runner)"]
    RUN --> SIM["simulator.py (FaultInjectingToolServer)"]
    SIM --> DB["state_store.py (SQLite Ledger, Orders, Bookings, Audit Log)"]
    RUN --> INV["invariants.py (ARL001-ARL005 Business State Assertions)"]
    INV --> RPT["reporter.py (Terminal / JSON / HTML Dashboard / eval-gate export)"]
```
