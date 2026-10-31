# Main design: a portable, explicit-device benchmarker

Current alignment: 2026-10-23. Implemented: CPU baseline/comparisons, fixed and
configurable RF, source NumPy CNN, and optional PyTorch CPU CNN revision two;
RF/PyTorch CNN have desktop controls and offline HTML/Markdown/JSON paths.
Verified: recorded source and extracted Windows worker runs on the development host;
visible GUI/browser, accessibility and clean-machine acceptance remain open.
Accepted direction, not implemented: common multi-workload session/report/resource
contracts below. General suite execution, accelerator adapters and shared caches remain
future work. The task tree owns status; diaries own historical verification.
See [the consolidation assessment](../../docs/alignment/consolidation_2026-10-23.md)
and [ADR-0002](../../docs/decisions/ADR-0002-incremental-workload-consolidation.md).

## Project authority and competition scope

The [competition charter](../../agent-design-and-project-goals-documentations/competition_rules_and_goals.md) owns
product priorities, M0-M7/MP milestone gates, evidence workflow, and submission obligations.
This file owns engineering boundaries and maps those priorities to technical goals.
Official rules remain authoritative as described by the charter; this design does not
independently verify or restate them. Recheck them before submission.

The broad CPU/GPU/NPU architecture below is a long-term direction. The competition P0
release is a reproducible CPU tool, a validated saved-report reader, Markdown export,
and one useful bounded second-workload OR input-size comparison, with evidence and a
Swedish explanation. A universal suite engine, second workload plus many sizes, GPU,
NPU, UI, predictor, and upload endpoint are not mandatory completion conditions.

## Product goal

Build a local-first benchmarker for Windows, Linux, and macOS that can deliberately
exercise each accessible CPU, GPU, and NPU execution target. Measure multiple kinds of
work, model artifacts, input shapes, batch sizes, and data sizes. Preserve enough context
to explain when a result is comparable, unsupported, invalid, or incomplete.

The product should answer which device/runtime works well for a particular workload
and size, including cases where the apparently weaker device is worth testing. It should
produce versioned JSON, readable Markdown and workload-appropriate offline HTML reports.
An explicit upload action may share a selected report with a future API.

Comprehensive means useful coverage with honest gaps, not every possible combination
or one universal score. Local measurements and reports must work without a server.

## Current source assessment

| Area | Implemented now | Remaining direction |
| --- | --- | --- |
| Discovery | Typed CPU/GPU/memory inventory, OS collectors, schema 0.1 | Verified runtime-target mapping; NPU inventory |
| Workloads | NumPy numerical baseline, sklearn RF, NumPy CNN, PyTorch CPU CNN | Representative coverage and qualified additional execution targets |
| Datasets | Workload-specific seeded generators, splits/digests; RF shared pools; PyTorch CNN saved arrays | Shared acquisition/retention policy, not one universal dataset |
| Experiments | Bounded per-family plans/runners; RF/CNN child supervision and partial evidence | Common lifecycle boundaries and bounded mixed-workload composition |
| Reports | Versioned readers/summaries, Markdown; RF and PyTorch CNN HTML | Common report structure with workload-specific metrics and compatibility |
| Interfaces | CLI, Tk controls and portable Windows GUI/console workers | Complete visible review; broader platform verification |
| Verification | Automated contracts and recorded development-host native runs | Tests do not establish untested devices, usability or clean-machine support |

`BenchmarkConfig`, result device literals, and `RunReport` are deliberately specific to
the current CPU workload. Do not turn them into a dictionary of arbitrary optional
fields. Introduce typed contracts alongside the existing path and migrate incrementally.

## Design ownership and target directories

All paths below are relative to `src/hardware_benchmark/`. Some future areas contain
design documents only; a proposed module is not an implemented API. `desktop/` is the
bounded M4B adapter described by its linked contract.

| Directory / authority | Owns | Does not own |
| --- | --- | --- |
| [discovery/](discovery/discovery_design.md) | Physical/system inventory and provenance | Runtime support or timing |
| [backends/](backends/backends_design.md) | Runtime probes, target selection, execution, synchronization | Suite policy or rankings |
| [datasets/](datasets/datasets_design.md) | Input specifications, generation, model/dataset artifact manifests | Workload timing or downloads during measurement |
| [benchmarks/](benchmarks/benchmark_design.md) | Workload definitions, correctness, metric semantics | UI, storage, or choosing the best device |
| [experiments/](experiments/experiments_design.md), [suite protocols](experiments/suites_design.md) | Questions/controls, plan expansion, challenges, orchestration, measurement policy, worker lifecycle | Workload mathematics or rendering |
| [reports/](reports/reports_design.md) | Versioned records, readers/writers, comparison rules, Markdown | Executing benchmarks |
| [presentation/](presentation/presentation_design.md) | Offline HTML explanation/charts; future exploration | Independent calculation of benchmark results |
| [desktop/](../../docs/m4b_desktop_design.md) | Native controls, one-child supervision and desktop session adaptation | Workload mathematics or a second reporting policy |
| [publishing/](publishing/publishing_design.md) | Explicit report submission and receipts | Automatic uploads or benchmarking |
| `cli.py`, `__main__.py` | Thin entry points into these services | Business logic duplicated from the services |

Keep shared Python rules in the [coding contract](../../agent-design-and-project-goals-documentations/coding_conventions_contract.md),
tool settings in [pyproject.toml](../../pyproject.toml), and test organization in the
[test guide](../../tests/README.md). A separate `core/`, `utils/`, plugin framework,
telemetry package, or model-management service is not needed yet. Extract a small shared
contract only when real imports require it; avoid a catch-all dependency layer.

## Reading and implementation workflow

The [task tree](../../agent-design-and-project-goals-documentations/task_tree.md) owns ready work, dependencies, statuses and task evidence.
Area G/W/R/E IDs are design references, not independent queues. Use the task's acceptance
contract and stop boundary; optional designs are context, not authority to expand scope.
Recurring session checks never become permanently checked tasks. P0 cannot be waived by
marking it deferred; only an explicit user scope decision reflected in the charter changes it.

The selected first comparison is the existing NumPy workload across three fixed small
sizes. It establishes a measurement pipeline, not ML inference. M2 is complete; the
selected M3 design is a CPU random-forest training/prediction pilot, independent of GPU
support. The earlier pinned-model inference recommendation remains a separate future
branch. See the [alignment analysis](../../docs/alignment_and_velocity_analysis.md) for
historical planning context. M3/M4 implementation is accepted; the task tree owns next work.


Use [AGENTS.md](../../AGENTS.md) for task-specific reading routes and verification.
This design owns technical contracts, not a second mandatory context-loading policy.
Inspect affected source/tests and adjacent contracts when crossing a boundary.

Follow PEP 8 with Ruff's 100-character width, Python 3.12+, and strict Pyright. Annotate
functions, use precise records/discriminated outcomes, and validate external `object`
values before narrowing. Avoid propagating `Any`, broad catches, and silent coercions.
Unknown values remain unknown. For Python changes run pytest, Pyright, Ruff lint/format;
for documentation changes verify links and consistency. The notebook is optional
historical explanation, never a build step or a second production implementation.

## Dependency direction and shared concepts

The CLI asks experiments to resolve a plan. Experiments use discovery, backend probes,
dataset/artifact resolution, and workload definitions. A worker executes one resolved
case. Reports validate and persist its outcome. Presentation reads reports and may
explicitly request a run through experiments. Publishing accepts a prepared report.
No lower layer imports the CLI, presentation framework, or network publisher.

- Inventory device: what the OS can describe; not necessarily executable.
- Execution target: a runtime/provider/device selector, with inventory linkage when known.
- Case: one resolved workload recipe + dataset/artifact specification + participant/target +
  challenge profile + measurement policy; retain versions and full configuration.
- Attempt (user-facing: trial): one execution of a case; retries never overwrite prior attempts.
- Session: one execution of a resolved, ordered plan, including outcomes of unstarted cases.
- Suite: a reusable, question-driven collection of case definitions; it is not a session.
- Comparison group: results meeting the declared comparability policy, not just matching names.

Reports own the serialized envelope; each area owns its domain payload and validation.
Experiments own plan and attempt lifecycle types. Backends own target/capability types.
Avoid importing serialization code back into computation just to manufacture a result.

## Non-negotiable measurement rules

Enumerate explicit targets instead of automatically selecting the fastest one. Never
label CPU fallback as a GPU/NPU result. Record requested target, observed placement,
verification evidence, and mixed/unknown placement. Unsupported work is a coverage
outcome, not a zero-time success. Matching hardware does not imply matching runtimes.

Preserve inputs/artifact identities, workload and policy versions, raw samples, actual
precision, timing boundaries, software versions, and conditions. Keep latency,
throughput, sustained utilization, and end-to-end pipeline measurements distinct.
Run comparative cases serially by default; intentional concurrency is a separately
declared challenge/scheduling scenario with workload and job identities preserved.
No automatic overclocking, driver installation, power-plan changes, or unbounded sweeps.

## Technical goals mapped to the charter

M0-M7/MP in the charter are the authoritative delivery milestones. G IDs below are
technical references used by area designs, not a competing dated backlog. All future
work is proposed. A runnable, evidenced slice matters more than completing scaffolding.

| Technical goal | Charter gate / priority | Minimum evidence or condition |
| --- | --- | --- |
| G0: CPU baseline and actual starting inventory | M0 / P0 | Preserve starting revision; inventory actual desktop/Surface; establish diary and usage evidence |
| G1: Trustworthy saved reports | M1 / P0 | Validate/read schema 1.0, Markdown, fixtures, unchanged CPU CLI |
| G2: Bounded CPU comparison | M2 / P0 | Second workload OR well-defined size experiment, case identity, raw samples, failure outcomes, reproducible result |
| G3: Explicit CPU versus GPU | GPU-SPIKE-01 / P1 | Timeboxed feasibility on actual hardware; verified native run OR documented rejection, with P0 preserved |
| G4: Small model inference | P1 future branch, separate from selected M3 | Pinned artifact/preprocessing, CPU reference, output checks; may start CPU-only without G3 |
| G5: NPU execution | Deferred without hardware/runtime access | Native evidence and a suitable model are required; never a competition release blocker |
| G6: Report exploration | M4 / P1; depends on G1 | Read-only viewer may ship before GPU/model support; Markdown remains the P0 presentation |
| G7: Report API sharing | Deferred; separate consumer/API agreement | No competition obligation requires building this service |
| Conditional prediction branch | MP / P2; stable M1/M2 plus data audit | At most one authorized branch, independent evaluation, baseline, coverage and uncertainty disclosure |
| Release and evidence | M5-M7 / P0 | Clean-environment reproduction, Swedish entry, evidence bundle, frozen release and user-controlled submission |

Use the charter's dates and scope-control triggers rather than maintaining another
schedule here. Its 6-8 hours/week is an unconfirmed planning assumption, not committed
capacity. Review weekly. Timebox accelerator feasibility after one or two focused
sessions without a working probe. If the minimum release is incomplete at the charter's
19 November checkpoint, stop feature expansion and protect reproduction/evidence.

Native checks on the actual desktop and Surface are preferred where practical. Record
unavailable hosts honestly. Native Linux/macOS and accelerator parity are longer-term
coverage goals, not prerequisites for an honest release on the verified environment.
Linux learning may use report pipelines or databases without migrating the host/driver.

## Migration and scope control

1. Keep today's CLI, CPU baseline, and schema 1.0 working while adding validated readers
   and Markdown output. Do not change the meaning of existing benchmark version 1.0.
2. At G2, extract only the orchestration needed by the chosen bounded comparison.
   A complete suite/session engine and directory migration are not M2 prerequisites.
   Move report/persistence code when it simplifies that slice, preserving imports with
   thin wrappers if needed. Migrate tests/docs with code; remove wrappers deliberately.
3. At G3, derive the smallest adapter protocol from the existing CPU path and one actual
   accelerator implementation. Workload definitions stay in `benchmarks/`; runtime-specific
   tensor calls and device handling belong in `backends/`.
4. Split benchmark families into subdirectories only when multiple implemented workloads
   make navigation difficult. Keep model manifests with datasets until a separate catalog
   is justified. Telemetry remains optional experiment instrumentation initially.

Heavy runtimes, presentation, and publishing are optional dependencies with lazy imports.
Check their supported Python/OS versions before selecting package constraints. Separate
worker environments may be needed for incompatible runtimes; do not promise all vendor
SDKs in one virtual environment. Core installation must remain useful on CPU alone.

The bounded M3 training slice is implemented and accepted; broader training frameworks,
distributed execution, a public leaderboard and exhaustive model coverage remain deferred.
Prediction is conditional research under charter section 7 and the MP gate,
not categorically excluded and not part of the minimum benchmark release. Sustained load and quantization are explicit later workload
contracts, not accidental side effects of longer runs.

## Evidence, release, and conditional extensions

Keep one backlog with the task fields and definition of done from charter section 10.
Link work to an M milestone, run IDs, checks, and remaining limitations. Maintain a short
dated session diary recording failures, decisions, AI help accepted/changed/rejected,
and learning. This is Markdown/evidence work; it does not restore notebook maintenance.
Keep AI usage accounting separate from benchmark metrics: local/cloud, tool/model,
counter semantics, measured versus estimated, method, and original evidence. Never
derive competition token totals from throughput or count cumulative snapshots twice.

The release bundle should preserve code revision, dependency/runtime versions sufficient
for clean reproduction, model/input identities, command/configuration, raw results,
sanitized example JSON/Markdown, supported-platform matrix, and narrative evidence.
Distinguish pre-competition starting material from new work. M5/M6 require Swedish
submission material and permitted images; the charter owns the exact obligations.
Retain private evidence separately with a backup. Ignored files are not a backup.
Freeze the submitted artifact set; a later organizer verification code is a traceable
metadata/source change that must not silently change evaluated benchmark behavior.

A predictor, if separately authorized after MP, consumes immutable measurement or
licensed external data without becoming a dependency of the benchmark runtime. Before
creating a predictor directory/design, define one target and provenance audit, grouped
splits without repeated-run leakage, simple baselines, held-out evaluation, and release
criteria. Two hosts do not support broad hardware prediction. The charter owns this
research protocol; do not duplicate it or assume the Blender option has been selected.

Use files first. SQLite is optional for demonstrated report-query needs; PostgreSQL,
MLflow, and FastAPI need a real consumer or useful course integration. They must not
replace authoritative raw JSON or block P0. No new infrastructure directory is required.

### Alignment decision: 2026-10-18

Context: the broad architecture could be mistaken for a required competition checklist.
Decision: retain its responsibility boundaries but make the charter's P0/P1/P2 gates
control implementation. Reduce G2's minimum, decouple CPU model trials and report browsing
from GPU success, and defer inaccessible NPU/publishing work. This review changes designs,
not executable behavior, hardware validation, or submission status. Revisit after capacity,
native backend evidence, or the MP data audit changes. No token totals are asserted here.

## Local document policy

Approved design documents are tracked in the current repository; the former
`*design.md` ignore rule is commented out. Check the actual checkout and Git state
before assuming a file is shared. Links are navigation, not automatic context loading.
Keep one authority per concern; the [documentation map](../../docs/documentation_map.md)
identifies owners. Preserve release contracts and evidence in the versioned/frozen bundle;
ignored generated artifacts still need a separate backup.

## Experiment vocabulary and ownership contract

Decision date: 2026-10-18, following the dataset/hypothesis discussion. This vocabulary is
the canonical project language for new designs. It does not rename existing Python APIs,
CLI flags, schema 1.0 keys, or W1 identities. A benchmark can mean an individual measurement
in older code; new prose should specify workload, trial, or suite when that is intended.

| Term | Contract | Owner |
| --- | --- | --- |
| Benchmark system | The application defining, executing, retaining, and explaining experiments | Main design |
| Test suite | Versioned question, controlled and varied axes, case selection, metrics, comparison policy, and coverage limits | Experiments; [suite contracts](experiments/suites_design.md) |
| Dataset recipe | Versioned specification for generating or acquiring input, including signatures, targets and preparation | Datasets |
| Dataset instance | Actual materialized input with shape, representation, provenance and content identity | Datasets |
| Dataset family / series | Related instances selected by a declared axis or purpose; not a training minibatch | Datasets and suites |
| Model specification | Architecture/hyperparameters/initialization or a pinned trained artifact; one component of an ML workload | Benchmarks with datasets artifact manifests |
| Workload / workload recipe | Versioned description of operations, optional model, input contract, stages, work, quality and timed regions; not a worker | Benchmarks |
| Stage | Named part of preparation, workload execution, evaluation or persistence with declared timing boundary | Workloads and experiments |
| Benchmark profile | Versioned selection of suites/workloads, dataset recipes, defaults, permitted edits, measurement and execution policies; not necessarily executable code | Experiments |
| Settings preset | Saved permitted choices tied to a compatible profile/version | Experiments |
| Challenge profile | Requested conditions and limits: thread policy, concurrency, residency, permitted targets, time/memory budgets; not the whole benchmark profile | Experiments; backends apply supported controls |
| Requested plan / resolved plan | User/profile intent versus explicit validated cases, order, policies and known limitations frozen for a session | Experiments |
| Participant | Evaluated system configuration: host/inventory references, selected execution target(s), runtime/build/driver and relevant software | Experiments resolves; discovery/backends supply evidence |
| Case | Fully resolved combination of recipes, participant, challenge and measurement policy | Experiments |
| Trial / attempt | One execution of a case, including failed or interrupted execution; retry is a new attempt | Experiments |
| Sample | One timed invocation or explicitly defined block within an attempt; not an independent trial | Workload/measurement policy |
| Session | One execution of a resolved plan; may include one or more explicitly selected suites | Experiments |
| Task | A schedulable unit such as preparation or one trial; not necessarily its own process | Experiments |
| Worker | Execution process assigned a task; not the workload definition or permanent owner of a dataset family | Experiments |
| Supervisor | Parent coordinator responsible for the plan, worker lifetimes, resource-lifecycle decisions and collected outcomes | Experiments |
| Pipeline | Explicit sequence/dependency graph of preparation and work; a suite defines a question, not a process or handoff | Experiments |
| Telemetry policy | Versioned declaration of requested sensors, scope, sampling interval and measurement boundaries; effective availability recorded separately | Experiments and reports |
| Result | Measured outcome and evidence of an attempt, with reasons and missingness | Reports |

The human-readable [vocabulary and pipeline guide](../../docs/benchmark_vocabulary.md)
explains these definitions, provides an example and links to area owners. This section is
the canonical terminology; the guide does not create a separate execution queue.

The dataset is what is processed; the workload is what is done; the challenge defines
conditions; the participant is the system doing it. These are conceptual boundaries,
not a requirement to implement a class or service for every noun. Challenge settings
are requests; effective settings and placement belong to observed evidence. A participant
label alone proves neither hardware identity nor comparability. In the competition charter,
"participant" may instead mean the human entrant; use "benchmark participant" where ambiguous.

For an inference-only workload, a pinned trained model is sufficient. A fixed-work
synthetic compute test may use arbitrary inputs/labels if clearly described; any learning
or quality claim requires a meaningful target recipe and declared initialization and
evaluation. Non-ML workloads need no model.
A suite may use several datasets or workloads, but declares which differences are intended
comparison axes. Shared membership alone never makes two results comparable.

Example (future design, not CLI syntax): dataset-shape suite -> equal-entry tall/square/wide
instances -> fixed-epoch training and prediction workload -> four-thread CPU challenge ->
one host/runtime participant -> three separate trials per resolved case -> saved results.
Each training trial starts from the declared initialization; samples within a trial must
not silently become continued-training repetitions presented as independent trials.

Owner direction, 2026-10-28: first pursue serial scheduling with at most one workload
worker active. Worker count and numerical-library threads per worker are separate controls;
request one thread for the initial baseline where enforceable and record effective settings
or unknown. The future session supervisor coordinates dataset acquisition, references,
retention and cleanup; actual preparation may be delegated to a worker. Existing RF/CNN
workers own their present family-specific resources; this decision does not implement a
shared manager, change old formats or approve every draft lifecycle detail.

## Dataset-suite direction and release boundary

The long-term direction includes generated datasets, training and inference lifecycles,
controlled hardware conditions, and explicit participant comparisons. H1-H5 are questions
to investigate, not asserted performance laws. Their authoritative protocols are in
[suite contracts](experiments/suites_design.md), with input semantics in
[datasets](datasets/datasets_design.md) and lifecycle semantics in
[benchmarks](benchmarks/benchmark_design.md).

The existing W1 size comparison is complete as M2/P0. It is
not an adaptive capacity search, ML training test, or complete H1 implementation. After
that foundation, prefer a minimal fixed-work training slice for the training research
branch, then shape and concurrency; sparsity and mixed types follow their specific gates.
The existing pinned CPU inference branch remains independently useful. This documentation
update selects neither branch for immediate implementation and changes no release gate.
Do not interpret deferral as removal of the training/dataset goal, or the goal as permission
to bypass P0. Record a scoped activation decision in the task tree before extending it.

## Selected M3 design and ownership

The implemented user-selected M3 extension is the [bounded random-forest pilot](../../docs/m3_random_forest_design.md).
It uses the existing area boundaries with separate RF result types, optional ML runtime,
and a specific train/predict/evaluate protocol. It replaces the immediate inference-only
recommendation; it does not activate GPU, a universal experiment engine or the hardware
predictor. The task tree contains the complete M3 sequence and acceptance evidence.
Existing M0-M2 evidence and P0 release remain valid. M3 implementation and native evidence are recorded in the task tree.

## Selected M4B desktop boundary

The [desktop contract](../../docs/m4b_desktop_design.md) owns the native launch/run/report
journey. `desktop` adapts the existing experiment and report services. A separate worker
keeps numerical work outside Tk; the controller owns cancellation and terminal state.
Session envelopes do not replace M1/M3 schemas. This is a bounded local supervisor, not
activation of multi-job orchestration or a hosted service.

## CNN-EXPERIMENT-01 activation

On 2026-10-20 the owner authorized a bounded configurable CPU CNN stage.
The [CNN contract](../../docs/cnn_experiment_design.md) owns its plans, generated images, SGD workload,
evidence and comparison limits. The task tree owns acceptance status.
Legacy defaults and formats remain unchanged. Desktop/package integration,
accelerators and the remainder of US6/H1-H5 are not activated by this stage.

## Configurable RF milestone selection

Selected 2026-10-20; design/task planning only in CE-DESIGN-01.
The [milestone contract](../../docs/configurable_rf_experiments_design.md) owns
the bounded profile/preview/trial/report/interface requirements and source audit.
Typed RF profiles and resolved plans extend the existing area boundaries; no universal engine.
Implementation requires separately authorized task stages; this selection is not
source, runtime, packaged or usability acceptance. The task queue owns status.


### Configurable RF execution slice implemented

CE-PROFILE-01/CE-RUN-01 add strict immutable profiles/plans, shared-pool fresh trials,
versioned evidence and owned source-worker cancellation/recovery. The
[milestone implementation contract](../../docs/configurable_rf_experiments_design.md#implemented-execution-slice-ce-profile-01--ce-run-01)
owns exact formats and limits. Legacy numerical defaults and validators remain unchanged.
Offline reporting, source public commands and custom desktop controls are implemented.
Manual desktop review remains; dual-launcher packaged dispatch is verified on the development machine. Native source evidence is not packaged/GUI acceptance.


### Configurable RF offline reporting

CE-REPORT-01 now implements read-only bounded recovery, compatibility groups, trial-level
statistics and JSON/Markdown export. CE-HTML-01 adds standalone SVG/HTML with chart-only
filters; source tests/static chart inspection pass, actual-browser review remains pending.
The [report contract](../../docs/configurable_rf_experiments_design.md#offline-report-implementation-ce-report-01--ce-html-01)
owns exact schemas, evidence and limitations. Source public commands and desktop profiles are implemented; desktop manual review and
browser review remain outstanding; custom packaging is implemented; existing defaults and legacy saved-report services are preserved.

## CNN foundation design selection

CNN-FOUNDATION-DESIGN-01 (2026-10-21) selects a separate typed PyTorch CPU
[training design](../../docs/cnn_training_foundation_design.md). It owns proposed
runtime qualification, synthetic data, fixed training/timing semantics and foundation
integration. The original selection was design-only; later CPU revision two
implementation is linked below. Legacy NumPy CNN/RF formats remain unchanged.

### CNN CPU revision two implementation

The separately authorized implementation is recorded in the
[owning CNN contract](../../docs/cnn_training_foundation_design.md) and
[acceptance evidence](../../diary/sessions/2026-10-22-cnn-implementation-01.md).
The earlier design-only note is historical. Native source and extracted dual-launcher
workers are verified on this development machine; visible GUI/browser review remains.
Legacy RF/NumPy CNN semantics and release obligations are preserved.

## Shared obligations and justified specialization

Accepted design direction, 2026-10-23; no existing wire format or runtime behavior changes.
Purpose: show how performance changes across ML workloads, sizes and configurations,
with evidence sufficient to explain differences and limits. New workloads may discover
requirements. Consistency of meaning is required before uniformity of implementation.

| Concern | Shared obligation | Workload-specific freedom / authority |
| --- | --- | --- |
| Configuration | Validate; preserve requested and resolved settings | Parameters and capability combinations; experiments |
| Data | Identify recipe, instance, splits and preparation | Input signature and representation; datasets |
| Execution | Identify cases/trials, expose progress, retain incomplete outcomes | Internal stages and cancellation boundaries; experiments/benchmarks |
| Measurement | Declare units, timed boundaries and observation population | Metrics, work counts and quality rules; benchmarks |
| Resources | State ownership, limits and retention | Allocation and runtime cleanup; experiments/datasets/backends |
| Reporting | Consistent navigation, coverage and provenance | Charts and explanations; reports/presentation |
| Comparison | State compatible dimensions and relevant differences | Scientific validity criteria; workload and suite contracts |

Reuse existing facilities when semantics fit. If they do not, record the concrete
mismatch and smallest necessary specialization. Extract shared code from understood
uses; do not prescribe a universal base class, plugin API or catch-all core directory.
Keep existing evidence readers and workload meanings stable during incremental changes.
The decision rationale and revisit triggers live in ADR-0002, not in a parallel roadmap.

## Discovery and contract maintenance

Use observation -> evidence -> affected owner -> decision -> task -> verification.
Classify each finding as workload-local, candidate shared need, evidenced shared need,
or research question. Not every discovery requires immediate generalization.
Record the observation in its workload/session evidence; move accepted lasting behavior
to its area contract and link an implementation task. Historical evidence is not a live
specification. Use the discovery record in [human inputs](../../docs/human_inputs.md).

Live contracts distinguish implemented behavior, verified evidence and limits, accepted
but unimplemented direction, and open questions. Link task status rather than repeating
it. The current status block takes precedence over explicitly dated historical selection
notes. Adopt the [workload design record](benchmarks/benchmark_design.md#workload-design-record)
when materially extending a workload; do not rewrite accepted recipes merely to fit it.

## Lifecycle and reporting contract review — 2026-10-26

Selected documentation work produced the [RF/CNN lifecycle candidate](experiments/lifecycle_contract.md)
and [measurement/comparison candidate](reports/comparison_contract.md), with
[static wireframes](presentation/report_wireframes.md) and synthetic scenario checks.
They elaborate existing area ownership and preserve current runtime/schema meanings.
The [session composition draft](experiments/session_composition_contract.md) is conditional;
the [MEASUREMENT-01 packet](../../docs/measurement_01_implementation_packet.md) is a proposed
single-family implementation after design acceptance and the existing release gate.
The task tree owns review status; no supervisor/report migration is implied here.
