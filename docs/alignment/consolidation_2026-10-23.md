# Workload consolidation assessment and documentation review

Date: 2026-10-23. Owner: Project Maintainer. Baseline: `private-revision-044`,
branch `codex/doc-align-01`. Scope: authorized documentation strategy, updates and review.
This dated assessment is not a specification, second queue or code authorization.
Accepted contracts live in their area documents; follow-ups live in the task tree.

## Assessment and disposition

| Inspected finding | Evidence / location | Disposition and authority |
| --- | --- | --- |
| Four workload paths have legitimate scientific differences | CPU, RF, NumPy CNN and PyTorch CNN workload modules/contracts | Preserve meanings; main design shared obligations and benchmark outline |
| RF/CNN supervisors and desktop paths partially duplicate lifecycle behavior | `experiments/rf_supervisor.py`, `torch_execution.py`, `desktop/custom_window.py` | Candidate extraction after state/failure design; experiments |
| CNN report reads evidence through execution code and reuses RF-named helpers | `reports/torch_report.py`, `experiments/torch_cnn_profiles.py` | Review dependency boundaries in a selected implementation; no rewrite now |
| RF and CNN reports have different presentation maturity | `presentation/rf_experiment_render.py`, `reports/torch_report.py` | Common content and specialized views; reports/presentation |
| RF pool reuse differs from CNN saved-array behavior and preparation timing | `datasets/random_forest.py`, `experiments/torch_execution.py` | Common lifecycle policy with explicit timing; datasets/experiments |
| Trials use different randomness policies | RF fixed estimator seed; PyTorch ordinal-derived initialization/shuffle | Preserve and label experimental populations; benchmarks |
| CNN evidence exposed partial-progress and persistence needs | [CNN acceptance](../../diary/sessions/2026-10-22-cnn-implementation-01.md) | Minimum execution record; experiments, not a universal logging framework |
| Overviews understate completed work | Main design, map, experiment/dataset/backend introductions, task overview | Correct current summaries; preserve historical evidence and limits |

The owner's decision is to preserve discovery through workload development while reducing
unjustified parallel framework, GUI and report work. [ADR-0002](../decisions/ADR-0002-incremental-workload-consolidation.md)
records alternatives. The main design owns obligations; no universal input format, class
hierarchy or shared metric schema has been frozen.

## Documentation position and review

The additions sit under existing authorities: architecture in main design; process records
and scheduling in experiments; artifact policy in datasets; measurement outline in benchmarks;
content/comparability in reports; presentation in presentation design. AGENTS/map route
agents, while the task tree retains exclusive scheduling authority. Human product prose,
user-story drafts and personal diary are preserved.

Review conclusions:

- The strategy is compatible with the existing local-first, explicit-evidence architecture
  and retained Tk/offline HTML decision. It does not replace the competition release scope.
- Shared obligations describe future adapter behavior, not retroactive validity conditions
  for old reports. Existing schemas/defaults and evidence remain authoritative for old runs.
- Process events, measurements, diagnostics, evidence checkpoints and resumable model
  checkpoints now have distinct meanings; exact shared wire contracts remain unresolved.
- User stories US1/US3/US6 already provide useful outcomes. The missing bridge is scenario
  -> owning contract -> implementation task -> evidence, not more persona descriptions.
- Remaining design questions include worker isolation, deadline/cleanup bounds, cache
  ownership/eviction, cross-session compatibility and instrumentation overhead. These
  need concrete scenarios before code extraction.
- Dated historical selection sections remain in some area documents. Current status
  summaries and later implementation records take precedence; further historical cleanup
  should preserve links and avoid duplicating task status.

## Next design artifacts

These are recommendations, not completed artifacts or an alternate task queue.

| Priority | Artifact and value | Suggested owner/location |
| --- | --- | --- |
| First | Lifecycle state/event table and failure matrix: make cancel, force-stop, crash, write failure and recovery observable | Experiments design, DESIGN-LIFECYCLE-01 |
| First | Report wireframes plus metric dictionary: shared layout with precise units, populations and missing-value behavior | Presentation/report designs, DESIGN-REPORT-01 |
| Next | One bounded mixed-suite scenario: RF then PyTorch CNN, preview, reuse, interrupt, reopen | Suite contract and DESIGN-SUITE-01; links to US1/US3/US6 |
| Next | Resource ownership sequence: acquisition, consumers, final release, retained files and failure cleanup | Dataset/experiment contracts within lifecycle/suite tasks |
| Supporting | Small story-to-contract-to-evidence table for selected criteria only | Selected task packet; no global duplicate tracker |
| Supporting | Dependency/seam review: reuse candidates, import direction and reasons for specialization | Main design/ADR if a consequential extraction is chosen |

Use concrete examples for design review: complete run; cancelled training with partial
epochs; unavailable runtime; evidence write failure; quality warning; missing telemetry;
changed seed/dataset/timing preventing comparison. Wireframes need these states before
visual polish. A sequence diagram can explain ownership better than a large class diagram.
Avoid a complete UML model, exhaustive model zoo or new requirements platform at this stage.

## Verification scope

Read-only source/design/story/evidence inspection preceded documentation edits. Review
checks relative Markdown links and anchors, diff whitespace, ownership/status consistency
and that changed repository files are Markdown only. No Python tests, benchmarks, GUI,
browser or package checks are rerun for these prose changes. The prior 557-test result
belongs to its dated acceptance record and is not fresh verification here.

Review results: 13 changed/new repository files, all Markdown; 200 relative links
and heading anchors checked with no missing targets. `git diff --check` passed.
Diff review corrected additional stale RF package-status statements in report design
and clarified that saved CNN arrays refer to the PyTorch path. No human story or
production code was changed. Changes remain uncommitted.
