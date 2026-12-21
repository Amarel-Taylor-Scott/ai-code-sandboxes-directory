---
name: ai-code-sandboxes-directory
description: Pure-stdlib curated directory and CLI for AI code execution sandboxes across agent code interpreters, microVM and userspace-kernel isolation runtimes, cloud dev environments, and serverless isolates.
---

# ai-code-sandboxes-directory

Use this skill to list, filter (by category or open-source license), search, export, and regenerate the curated directory of AI code sandboxes and isolation runtimes (`sandbox-dir` / `python3 main.py`).

## Guarantees and Scope

- Pure Python 3.10+ standard library runtime (`argparse`, `csv`, `dataclasses`, `enum`, `json`, `pathlib`): zero third-party runtime dependencies and zero network calls.
- Schema-validated catalog (`data.py`): every `Tool` record captures `name`, `vendor`, `category` (`code_interpreter`, `microvm_isolation`, `dev_env`, `serverless`), verified `license`, `open_source`, `note`, `repo` / `homepage`, and `tags`.
- Deterministic `README.md` generation (`report.py` via `python3 main.py generate`) verified in CI via `git diff --exit-code README.md`.

## Deterministic CLI Workflow

```bash
# 1. List all code sandboxes or filter open-source / category subsets
python3 main.py list
python3 main.py list --open-source
python3 main.py list --category microvm_isolation
python3 main.py list --category code_interpreter

# 2. Search across sandbox names, vendors, isolation primitives, and tags
python3 main.py search microvm
python3 main.py search wasm
python3 main.py stats

# 3. Export machine-readable JSON or CSV
python3 main.py export --format json
python3 main.py export --format csv > /tmp/ai_code_sandboxes.csv

# 4. Regenerate README.md after updating data.py or report.py and run tests
python3 main.py generate
PYTHONPATH=. python3 -m pytest -q
```

## Continuous `0-100` Analog Confidence Calibration

Pair hard structural execution isolation (`Firecracker`, `gVisor`, `nsjail`, `E2B`, `Pyodide`) with an **Analog `0-100` Org Brain** (`org-brain-generator`) where sandbox verification receipts, benchmark traces, and architectural claims carry continuous `0-100%` (`0-100`) Analog Confidence, Signal Strength, and Contention scores calibrated around **`70%` (`70/100`) Default Usable Confidence** (`default_usable_confidence_0_100 = 70`), retaining sub-`70%` experimental runs in the manifold with their exact `0-100` score.

## Reference Files

- Generated catalog overview: [README.md](README.md)
- LLM discovery index: [llms.txt](llms.txt)
- Attribution and prior-art notice: [ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md)
- License terms: [LICENSE](LICENSE)
