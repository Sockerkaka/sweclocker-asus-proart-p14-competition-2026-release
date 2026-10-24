# CNN-EXPERIMENT-01 acceptance

Date: 2026-10-20, Europe/Stockholm (work began on 19 October). Contributor: Codex.
Owner authorized implementation after clarifying CNN, gradient descent and reproducible
generated dataset intent. This record is engineering evidence, not the owner's personal diary.

## Outcome and scope

Implemented one bounded stage: configurable NumPy CPU CNN, reusable declarative plans,
deterministic generated images, independent training trials, strict preview, per-trial
evidence and offline JSON/Markdown comparisons. [Contract](../../docs/cnn_experiment_design.md)
owns the exact behavior. Legacy benchmark defaults, RF paths and saved-report formats remain.
Existing branch `codex/doc-align-01`, base revision
`private-revision-046`; changes remain uncommitted.
The pre-existing deletion of `1792442661008.png` was preserved and is unrelated to this work.

## Verification

Project interpreter: `.venv/Scripts/python.exe`, Python 3.14.7, NumPy 2.5.4, Windows AMD64.
No new dependency installed. All commands below were run from the requested GitHub checkout.
Exact commands, outputs and exit codes are retained in
[check logs](../artifacts/cnn-experiment-01/).

| Check | Result | Evidence |
| --- | --- | --- |
| `python -m pytest -q` | 455 passed, 28.89 seconds | [log](../artifacts/cnn-experiment-01/check-0.txt) |
| `python -m pyright` | 0 errors/warnings | [log](../artifacts/cnn-experiment-01/check-1.txt) |
| `python -m ruff check .` | passed | [log](../artifacts/cnn-experiment-01/check-2.txt) |
| `python -m ruff format --check .` | 147 files formatted | [log](../artifacts/cnn-experiment-01/check-3.txt) |
| `git diff --check` | passed; Git noted configured LF/CRLF normalization | [log](../artifacts/cnn-experiment-01/check-4.txt) |

Automated CNN checks use tiny actual CPU computations for scalar convolution comparison,
central differences for all 50 gradients, deterministic learning, fresh trials, data hashes,
prefixes/splits and sample/update semantics. Fault/discovery tests are explicitly simulated:
malformed plans, budget rejection, cancellation, allocation/numeric faults, programming crash,
disk failure, corrupted reports, no execution during preview/offline summary and no overwrite.
They are not native foreign-OS or packaged-executable evidence.

Initial focused tests passed; initial strict typing found unknown JSON-list/lambda types
and Ruff found style issues. Those were repaired before the successful complete gate above.
No speed threshold is used for correctness acceptance.

## Native source-CLI evidence

Executed the committed-format [example plan](../../docs/examples/cnn-size-plan.json) with
two cases and two fresh training trials each. Session ID:
`b271bd83-ad92-4d37-9acf-b872f19fe0b6`. Created 2026-10-20 00:21:14 Europe/Stockholm
(serialized UTC 2026-10-19T22:21:14.309528+00:00).

Commands: `python -m hardware_benchmark cnn validate PLAN`, `cnn run PLAN --output-dir DIR
--host-label local-windows-desktop --source-revision REV`, `cnn summarize DIR --output-dir NEW_DIR`,
then the legacy `--rows 16 --columns 16 --seed 42 --output-dir DIR` invocation. Each exited 0.
Logs retain exact absolute paths and revision arguments:
[preview](../artifacts/cnn-experiment-01/native-command-0.txt),
[run](../artifacts/cnn-experiment-01/native-command-1.txt),
[offline export](../artifacts/cnn-experiment-01/native-command-2.txt),
[legacy CPU](../artifacts/cnn-experiment-01/native-command-3.txt).

| Image size | Trial | Train seconds (sum of 20 epochs) | Held-out accuracy |
| --- | --- | --- | --- |
| 8 x 8 | 0 | 0.025770200 | 1.000000 |
| 8 x 8 | 1 | 0.024142700 | 0.906250 |
| 12 x 12 | 0 | 0.034493900 | 1.000000 |
| 12 x 12 | 1 | 0.034870300 | 0.937500 |

64 train/64 held-out images, batch 16, learning rate 0.5, dataset seed 42, model seeds 7/8.
All four completed 80 updates. No reruns were selected for a preferred result.
Offline Markdown was byte-identical to the original. The native legacy CPU run succeeded.

[Raw session and trials](../artifacts/cnn-experiment-01/native-run/),
[readable report](../artifacts/cnn-experiment-01/native-run/summary.md),
[artifact SHA256 manifest](../artifacts/cnn-experiment-01/native-artifact-sha256.json).
The immutable native plan records hardware discovery, runtime and SHA256 of every executed
application source module, including uncommitted code. Finalization verified those hashes
against the current files. [Change hashes](../artifacts/cnn-experiment-01/change-sha256.json)
identify this stage's code/docs/tests outside the base revision.

## Interpretation and remaining acceptance gaps

These are short functional native observations on one host, not a controlled hardware ranking
or general ML quality claim. Larger images change work and geometry. Independent trial quality
varied even on this simple generator; speed alone is not model quality. Thread counts,
thermal/power state and competing load remain unknown. NumPy is a float64 CPU reference,
not a GPU/framework benchmark. Allocation estimates are not enforced memory or time caps.

No native packaged CNN execution, desktop controls, Surface, Linux/macOS or accelerator
verification was performed. The existing packaged RF application was not rebuilt. Full US6
GUI/package consistency remains future acceptance work, explicitly outside this stage.
Artifacts are local repository evidence; an independent backup was not established here.
No publication, deployment, upload or submission occurred. No external implementation blocker
remains. Next ready task: RELEASE-01, separate authorization; stop at this completed stage.

AI assistance produced the implementation, tests and documentation; no human learning
experience or token total is invented. No usable provider token counter was available here.
