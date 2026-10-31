# CE-PROFILE-01 / CE-RUN-01 — 2026-10-20

Authorized scope: implement bounded RF profiles, deterministic plan resolution and shared
execution/evidence. Stop before CE-REPORT-01, public commands, GUI and packaging.
Base revision: `private-revision-043`, branch `codex/doc-align-01`;
starting tree clean. This evidence describes dirty working sources, not an invented commit.

## Changes and decisions

Strict 64 KiB JSON profiles; explicit fixed recipe; supported-size subset and 1-3 trials;
deterministic frozen plans and hashes; saved plan snapshot; fresh models/shared immutable
pools; distinct prediction samples; completed-phase checkpoints; terminal outcomes,
tracebacks and source/runtime provenance; owned child cancel/terminate/reap and recovery.
See [exact implementation contract](../../docs/configurable_rf_experiments_design.md#implemented-execution-slice-ce-profile-01--ce-run-01).
The existing numerical RF service gained optional out-of-timer checkpoints. Legacy
serializers, validators, commands, default workloads, desktop and packaging are unchanged.

The task's summary-schema freeze moved to CE-REPORT-01 before its producer: this stage
does not implement summary statistics or exports. No other milestone was activated.

## Verification

Project `.venv/Scripts/python.exe` used throughout. Exact commands/exit codes:
[checks.json](../artifacts/ce-execution-01/checks.json); logs alongside it.
Full `python -m pytest -q`: **487 passed**, including installed ML tests and legacy RF/
desktop compatibility tests. `python -m pyright`: zero errors/warnings.
`python -m ruff check .`, `python -m ruff format --check .`, `git diff --check`: pass.
Focused profile/execution tests: 32 passed.

Automated tests use explicitly simulated models for fresh-model counts, one pool per run,
hash reuse, cancellation after fit, unexpected programming failures, committed-evidence
corruption/recovery, write failure, and shared-pool mutation before the next fit.
An actual owned sleeping OS child tests terminate/reap, but is a lifecycle simulation,
not a native RF run. A fake clock verifies checkpoint work is outside timing boundaries.
Preview tests forbid pool generation and runtime loading. Rejection tests cover duplicate/
unknown fields, types, unsupported version/settings, bounds, nonfinite/deep/invalid UTF-8
JSON and oversized input. Configuration editing does not change an already resolved plan.

Native source-worker command, from repository root:

```text
.venv/Scripts/python.exe diary/artifacts/ce-execution-01/native_ce_run.py
```

The final run reloads the saved two-size/three-trial profile, launches the actual project
worker and pinned sklearn runtime, and validates six ok outcomes, each with one fresh
fit and five prediction samples. It records source hashes and hardware/runtime metadata.
See [final native manifest](../artifacts/ce-execution-01/verified/native/manifest.json),
[saved profile](../artifacts/ce-execution-01/verified/profile.json),
[preview](../artifacts/ce-execution-01/verified/preview.json), and
[acceptance identities/raw fit durations](../artifacts/ce-execution-01/acceptance.json).
The earlier `native/` pilot remains intact; `verified/native/` covers the final source.
The script deliberately refuses to overwrite existing evidence. To repeat, use a fresh
artifact directory. Its external 120-second watchdog is not a service timeout guarantee.

## Limits and stopping point

No external blocker. No new public command, GUI, HTML/Markdown experiment report or
packaged binary was implemented/executed. No second host or accelerator verification.
No process-wide memory cap, hard timeout, power-loss durability or atomic multi-file
transaction is claimed; a full disk can prevent final reporting while existing evidence
remains retained. Recovery is bounded and has no resume/retry behavior.

CE-PROFILE-01 and CE-RUN-01 done; CE-REPORT-01 ready but not activated. RELEASE-01,
SUBMIT-01, VERIFY-01 and outstanding M4 review obligations remain open as before.
Nothing was published, uploaded or deployed.
