# Presentation design

Parent: [main design](../main_design.md). M4A HTML and M4B Tk controls are implemented;
Project Maintainer reported successful manual use. Broader accessibility/novice review remains open.
The [accepted launcher ADR](../../../docs/decisions/ADR-0001-launch-interface.md) owns the
interface choice; M4 contracts own behavior. No Streamlit app.

## Terminology and visualization direction — 2026-10-28

Use [canonical vocabulary](../main_design.md#experiment-vocabulary-and-ownership-contract)
and the [illustrated guide](../../../docs/benchmark_vocabulary.md) for UI labels and the
user's working PowerPoint. Present suites as questions, plans as ordered work, and workers
as execution resources. Show cases, trials and stages with text/icons as well as colors;
profile and GUI previews must expose unsupported combinations and the resolved order.

Future reports may add heatmaps, interactive 3D views and fitted curves only where axes,
measurement coverage, uncertainty and accessible alternatives are clear. No shape or
fitted function is evidence of a bottleneck by itself. Existing offline HTML and Markdown
remain the selected architecture; advanced views, Streamlit and a new UI are not activated.

## Execution ownership

The [task tree](../../../agent-design-and-project-goals-documentations/task_tree.md) is the single active queue. Milestones below describe
capabilities, not automatically authorized tasks. Read only the selected task's contracts;
retain blocked/deferred distinctions and record native evidence separately from simulation.

## Competition scope and demonstration

The [charter](../../../agent-design-and-project-goals-documentations/competition_rules_and_goals.md) makes the interactive browser
M4/P1. A clear Markdown report is sufficient for P0; GPU, model, and NPU support are not
dependencies of V1. Prioritize one understandable comparison and visible limitations
over a large dashboard. M4B supplies the accepted bounded run controls. New execution
features and server sharing remain separately gated.

M5's demonstration and submission explanation should be Swedish; internal engineering
docs may stay English. UI localization is optional, not a new prerequisite. Prepare
readable views/screenshots from real saved runs showing the previous obstacle, AI-assisted
process, working result, and failures. The charter owns image/video and rights requirements.
Avoid incidental personal paths, usernames, or private prompts in public examples.
Label any prediction separately from measurements, and any fixture/demo simulation clearly.
An organizer verification code can be shown in an existing description/source view with
a traceable change; do not build an About UI solely for that possibility.

## Purpose and boundary

Help a person explore saved benchmark evidence and understand device/workload tradeoffs.
The selected M4A slice is a self-contained HTML export; Streamlit remains a possible later option.
Keep it outside the import path needed for CPU benchmarking. Read validated report models
through reports; use the same comparison policy and Markdown export as the CLI.
No independent benchmark loop, schema parser, or hidden ranking formula belongs here.

## First useful interface

- Select saved runs/sessions and see schema compatibility, completion, and coverage.
- Filter by workload, model/artifact, shape/batch/size, precision, runtime, device, and
  timing mode. Show why results cannot be compared directly.
- Display latency distributions, throughput versus size, correctness/quality evidence,
  and optional memory/load telemetry with clear units and missingness.
- Keep CPU, each GPU, NPU, unsupported cases, and mixed/unknown placement visible.
  Do not make the fastest successful result the only visible evidence.
- Export Markdown and selected JSON through report services. Large collections need
  bounded loading/pagination, and any cache must invalidate when source artifacts change.

Charts use validated records; label log axes and distinguish per-call samples from
independent sessions. Do not imply confidence intervals that were not calculated under
a defined statistical policy. Avoid loading raw model weights or datasets to view results.

## Optional execution and sharing controls

Add execution controls only after the experiment service supports stable job IDs, progress,
cancellation, and durable results. A UI rerender must not launch another benchmark.
Show the resolved plan and budgets before an explicit run action; persist background job
state independently of the page session. Viewing a report must never trigger benchmarking.

A later Send data to server action opens the publishing preview and submits only after
the user chooses that action. Use publishing's idempotency and receipt handling so UI
rerenders/retries do not duplicate records. Rendering and exporting remain usable offline.

## Milestones and acceptance

- V1 / G6, depends on R1: Read-only local browser, filters, distributions, coverage, and
  Markdown export using fixtures; test incompatible reports, empty collections, failures,
  missing metrics, and bounded rendering of large inputs.
- V2 / after E2 and R2: Optional run/cancel controls. Test rerender/reconnect behavior,
  duplicate clicks, worker interruption, and results surviving browser closure.
- V3 / after P1: Explicit submission UI, preview, progress, failure, and receipt views.

V1 has the bounded M4A RF slice below; remaining capabilities are deferred. Public hosting, authentication, multi-user execution, and remote
benchmark control require a separate deployment design; they are outside this local UI.

## Dataset-suite language and planned views

Use the [canonical vocabulary](../main_design.md#experiment-vocabulary-and-ownership-contract):
suite (question), dataset (input), workload (operations/model), challenge (conditions),
participant (system/runtime), and trial (attempt). Keep beginner-facing labels concise
while allowing inspection of full recipes, resolved settings and provenance. Human
competition entrant and benchmark participant are different meanings.

For [H1-H5](../experiments/suites_design.md), show the varied axis and fixed conditions,
raw versus prepared dimensions, measured stage, work/quality target, and missing controls.
Display per-trial timeout separately from total session budget and memory estimate/cap.
Label capacity results "largest tested"; show untested gaps and timeout/OOM/budget-skipped
cases. Concurrency views distinguish total throughput, makespan and individual job latency.
Never connect missing/censored points as measured successes or imply a guaranteed trend.
These are future views using report services, not authorization to implement a dashboard.

## M4A selected implementation

The [M4A contract](../../../docs/m4a_report_viewer_design.md) owns the first offline RF HTML
viewer, audience decisions, controls, input/embedding safeguards and review checklist.
`rf_html.py` calls the shared RF summary service; `rf_assets.py` holds bundled CSS/JS.
The task tree distinguishes implementation acceptance from pending browser/usability review.

## Selected M4B implementation

The [desktop contract](../../../docs/m4b_desktop_design.md) supersedes the broad V2 entry
suggestion for this bounded single-job native interface. It reuses the M3 comparison and
M4A HTML export. No browser service/reconnect layer is needed. Progress and cancellation
belong to the desktop worker/controller; presentation remains offline. Wider history,
submission and browser controls remain deferred.

## Configurable RF milestone selection

Historical selection: CE-DESIGN-01, 2026-10-20. Bounded RF implementation now exists;
the task queue owns remaining review status.
The [milestone contract](../../../docs/configurable_rf_experiments_design.md) owns
the bounded profile/preview/trial/report/interface requirements and source audit.
Interactive trial views consume report-owned statistics; no independent calculation or execution in HTML.
The selection itself was planning-only; later implementation and evidence are linked
from the task queue. Native worker evidence does not close usability review.


### Configurable RF offline reporting

CE-REPORT-01 now implements read-only bounded recovery, compatibility groups, trial-level
statistics and JSON/Markdown export. CE-HTML-01 adds standalone SVG/HTML with chart-only
filters; source tests/static chart inspection pass, actual-browser review remains pending.
The [report contract](../../../docs/configurable_rf_experiments_design.md#offline-report-implementation-ce-report-01--ce-html-01)
owns exact schemas, evidence and limitations. Source public commands and desktop profile controls are implemented; manual desktop review
and browser review remain outstanding; custom packaging is implemented; existing defaults and legacy saved-report services are preserved.

## CNN foundation design selection

CNN-FOUNDATION-DESIGN-01 (2026-10-21) selects a separate typed PyTorch CPU
[training design](../../../docs/cnn_training_foundation_design.md). It owns proposed
runtime qualification, synthetic data, fixed training/timing semantics and foundation
integration. The original selection was design-only; later CPU revision two
implementation is linked below. Legacy NumPy CNN/RF formats remain unchanged.

### CNN CPU revision two implementation

The separately authorized implementation is recorded in the
[owning CNN contract](../../../docs/cnn_training_foundation_design.md) and
[acceptance evidence](../../../diary/sessions/2026-10-22-cnn-implementation-01.md).
The earlier design-only note is historical. Native source and extracted dual-launcher
workers are verified on this development machine; visible GUI/browser review remains.
Legacy RF/NumPy CNN semantics and release obligations are preserved.

## Consistent report experience

Accepted direction, 2026-10-23; RF has interactive HTML while PyTorch CNN currently has
a simpler meter/preformatted report. Neither establishes a common report shell yet.
The [report contract](../reports/reports_design.md#common-report-contract) owns content
and comparison meaning; presentation owns layout, navigation and workload-specific views.

Use a common session overview and chapter order: question, configuration differences,
headline results with units/boundaries, variation, coverage and evidence. RF may expose
tree/fit details; CNN may show learning observations when actually recorded. Common shape
does not require identical plots. Stable labels/icons supplement color; filters must not
hide failure coverage. Provide links from aggregate values to contributing trials and
explicit explanations for incompatible comparisons. Keep technical detail expandable.

Review existing renderers and desktop services before adding a new parallel path; record
the semantic mismatch if specialization is needed. Report wireframes should be exercised
with success, low quality, missing telemetry, incompatible results and cancellation, not
only ideal data. Visible keyboard/browser/accessibility review remains separate from
static source checks. Tk/offline HTML remains the accepted interface choice.

## Strategy 3 contract review — 2026-10-26

The [report wireframes](report_wireframes.md) apply the report-owned qualification
rules to success, partial, low-quality, missing and incompatible evidence. They are
static DESIGN-REPORT-01 review examples, not implemented HTML or browser acceptance.
The task tree retains visible-review gaps.
