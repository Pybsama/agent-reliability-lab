---
name: Good first issue / enhancement
about: Propose a new Incident Museum case, Indic/regional scenario, invariant, or adapter
title: ""
labels: ["good first issue", "help wanted"]
---

## Goal

Describe the incident case, business-state invariant, regional language scenario, or adapter to add.

## Acceptance criteria

- Zero external runtime dependencies (Python 3.10+ stdlib only)
- Unit tests added in `tests/` passing under `python -X warn_default_encoding -W error::EncodingWarning -W error::ResourceWarning -m unittest discover -s tests -v`
- Any synthetic vs documented incident clearly tagged with `provenance`
