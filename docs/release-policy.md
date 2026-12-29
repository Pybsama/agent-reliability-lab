# Release Policy

- Follows Semantic Versioning (`MAJOR.MINOR.PATCH`).
- All releases require green `unittest`, full `agentlab test --suite all --agent resilient`, and `agentlab reproduce ALL --fixed` verification across Ubuntu and Windows (Python 3.10–3.13).
