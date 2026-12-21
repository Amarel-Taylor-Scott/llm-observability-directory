---
name: llm-observability-directory
description: Curated, pure-stdlib Python registry and CLI catalog of LLM tracing, evaluation, replay debugging, claim verification, AI gateway analytics, and prompt management tools.
---

# llm-observability-directory

Use this skill when discovering, filtering, or exporting LLM observability platforms, OpenTelemetry tracing libraries, deterministic replay debuggers, claim-grounding auditors, and gateway budget firewalls.

## CLI Workflow

```bash
pip install -e .
obs-dir list
obs-dir list --open-source --self-host
obs-dir search replay
obs-dir export --format json
python main.py generate
```

## Highlighted Pure-Stdlib Ecosystem Cross-Links

- [replay-diff-kit](https://github.com/Amarel-Taylor-Scott/replay-diff-kit): MIT deterministic replay debugger with binary-search FNV-1a state-hash divergence bisection and JSON snapshot diffs.
- [claim-consistency-auditor](https://github.com/Amarel-Taylor-Scott/claim-consistency-auditor): MIT pure-stdlib claim consistency and contradiction auditor for multi-document LLM outputs.
- [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator): MIT Org Brain workspace generator with 0-100 analog calibration metrics, bi-temporal audit logs, and RFC 8785 hash-chained delta verification.
- [agent-cost-shield-proxy](https://github.com/Amarel-Taylor-Scott/agent-cost-shield-proxy): MIT multi-agent budget firewall, infinite-loop circuit breaker, and model-tier router.
- [Teleion Labs Context Grader](https://app.teleionlabs.com/grader): Free interactive Org Brain and context-readiness grader (`https://teleionlabs.com/`).

## Verification

```bash
python main.py generate
pytest -q
```
