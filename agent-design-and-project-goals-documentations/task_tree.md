# Hardware benchmarker execution guide

Updated: 2026-10-30. Owner: Project Maintainer. Applies to human contributors and coding assistants.
The [charter](competition_rules_and_goals.md) owns product priorities and release gates;
[main design](../src/hardware_benchmark/main_design.md) owns architecture; area designs own
behavioral contracts. This file owns task selection, dependencies, status, and evidence.
The earlier checklist is preserved in [the archive](../docs/history/task_tree_2026-10-18.md)
for historical context only; its checkmarks are not current execution instructions.

## Control panel

| Field | Current value |
| --- | --- |
| Active milestone | Configurable RF plus optional CPU CNN revision two verified locally; visible desktop/browser acceptance and prior M4 review remain open |
| Current implementation task | Strategy 3 lifecycle/report candidates prepared for review; no runtime slice activated |
| Next ready task | B1.2/B1.3 metric and chapter preparation; runtime work retains release/exception gate |
| Last runtime-verified revision | private-revision-028 + recorded UI-label repair, 2026-10-25; full gates and extracted r3 CPU/RF/CNN evidence in RELEASE-01 session |
| Scope decision | Preserve CPU schema/workload 1.0; prioritize the tested-machine benchmark and complete run/report experience; aggregation/predictor remain future goals |
| Blockers | Owner Firefox report review recorded; full custom-profile, accessibility/novice, clean-machine and usage/material review remain open |
| Optional branches | M4A/M4B selected; CNN-EXPERIMENT-01 activated; public distribution remains deferred |

Current source capabilities and limitations are summarized in the
[main design](../src/hardware_benchmark/main_design.md#current-source-assessment).
NumPy CNN source-only acceptance is distinct from the later PyTorch CNN desktop/package
worker evidence. Neither closes pending visible UI/browser or clean-machine review.
The 2026-10-23 consolidation is documentation-only and does not activate a new code stage.

**Current direction and evidence.** The [backend-first plan](../docs/balanced_backend_first_plan.md)
and [session strategy study](../docs/research/session-mvp-strategies-2026-10-29.md)
propose one serial RF→CNN session with independent-failure continuation, two-stage stop
and suite-owned report sections. The strategy study is dated 2026-10-29. The [session UX packet](../docs/unified_session_design_packet.md),
[canonical vocabulary](../src/hardware_benchmark/main_design.md#experiment-vocabulary-and-ownership-contract)
and [illustrated guide](../docs/benchmark_vocabulary.md) record the owner direction,
including 2026-10-28 terminology alignment. They do not imply implemented parent
supervision or accept every candidate design.

The B0 scenarios and B1.1 identities recorded 2026-10-30 are in the [session candidate](../src/hardware_benchmark/experiments/session_composition_contract.md)
and [baseline](../docs/b1_1_baseline_2026-10-30.md). The [spring-cleaning audit](../docs/spring_cleaning_plan_2026-10-30.md)
and [cleanup record](../docs/spring_cleaning_execution_2026-10-30.md) document the
pause and verified removals; remaining B1 and runtime work were not performed by cleanup.
Existing release/exception gates and design review statuses remain unchanged.

The [human report review](../docs/releases/2026-10-25/human-release-review.md) is partial
browser evidence, not completed accessibility, novice, all-profile or clean-machine review.
Historical milestone evidence: [M0/M1](../diary/sessions/2026-10-18-m1.md) and
[M2](../diary/sessions/2026-10-18-m2.md). The [six research-informed strategies](#research-informed-next-steps--2026-10-25)
include completed research and open proposals; they do not activate new implementation.

The [shared chapter and telemetry game plan](../docs/shared_chapter_telemetry_game_plan.md)
maps the owner’s report direction to the existing design/measurement tasks and
six proposed implementation steps. It does not create a queue, activate runtime
work, accept all candidate contracts or change the release gate.

## Selection and status

Use statuses `backlog`, `ready`, `in_progress`, `review`, `done`, `blocked`, `deferred`.
Priority P0/P1/P2 and trigger are separate fields. `blocked` needs a dependency, owner,
and next action; `deferred` is a scope decision, not an unfinished mandatory gate.
Only `done` implies accepted evidence. A missing evidence record is not proof of failure,
but it is also not fresh verification. Preserve historical claims without inventing results.

A named user task takes precedence. Otherwise select the highest-priority ready task
whose dependencies are done, breaking ties by table order. Resume an in-progress task
before starting another. A future-trigger task is not ready merely because it appears first.
Mark backlog work ready when dependencies and its stated input decisions are satisfied.
Only one main implementation task per contributor. Do not implement an entire milestone
when the request is to perform the next task.

Recurring checks are not permanently completed tasks: confirm repository, branch/status,
environment, applicable instructions and unrelated changes. Follow [AGENTS.md](../AGENTS.md)
for conditional reading routes; this queue owns selection/status rather than loading policy.
If required local guidance is missing, report it and obtain the relevant context; do not
guess a contract or replace it with the archived checklist.

## Verification and completion protocol

1. Identify the selected task, desired user-visible outcome, and acceptance cases.
2. Check source against the contract. Resolve routine implementation choices autonomously.
   Consequential changes to schema, public behavior, dependencies, or product scope need
   an explicit documented decision within the user's authorization; do not quietly relax tests.
3. Implement the smallest complete behavior with its tests. Expected edit areas are guidance;
   justify necessary adjacent edits. Put unrelated findings in backlog rather than fixing them.
4. Run the focused command; repair only that slice and inspect the diff for drift.
5. For changed Python run strict typing/lint/format checks. At milestone completion run
   the full suite plus the appropriate bounded end-to-end demonstration.
6. Record evidence, move to done only when acceptance passes, update the control panel,
   and report the next ready task. Stop at the task boundary unless continuation is authorized.

From repository root using the selected project Python (Windows may use `.venv/Scripts/python.exe`):

```text
python -m pytest -q
python -m pyright
python -m ruff check .
python -m ruff format --check .
```

Documentation-only checks: local links/anchors, task IDs/dependencies, contract consistency,
and truthful status labels. Do not rerun benchmarks for prose changes. Focused test paths
listed below are planned deliverables until their task creates them; a missing test file
cannot count as a passing check. No fragile runtime speed thresholds in correctness tests.

Evidence record for each completed task: ID/outcome; revision plus dirty-diff identity if
needed; date/environment; exact commands and results; artifact paths/digests; remaining
limits; next ready task. Keep records in `diary/sessions/` as created by M0-BASE-01.
Separate source-observed, automated-test, and native-device evidence. AI token accounting
is a separate ledger, not inferred from elapsed time, credit usage, or benchmark throughput.

## Execution queue: required release and selected M3 extension

| ID | Priority | Status | Depends on | Trigger | Outcome |
| --- | --- | --- | --- | --- | --- |
| M0-BASE-01 | P0 | done | none | now | Reconcile baseline and retain one native evidence record |
| M1-CONTRACT-01 | P0 | done | M0-BASE-01 | now | Fixtures and contract conformance table |
| M1-VALIDATE-01 | P0 | done | M1-CONTRACT-01 | now | Pure typed validation with behavioral tests |
| M1-READ-01 | P0 | done | M1-VALIDATE-01 | now | Bounded offline JSON reader |
| M1-MARKDOWN-01 | P0 | done | M1-READ-01 | now | Deterministic Markdown renderer |
| M1-EXPORT-01 | P0 | done | M1-MARKDOWN-01 | now | Backward-compatible export CLI and M1 evidence |
| M2-CASES-01 | P0 | done | M1-EXPORT-01 | now | Explicit case identities and manifest contract |
| M2-RUN-01 | P0 | done | M2-CASES-01 | now | Three serial cases with immutable reports |
| M2-SUMMARY-01 | P0 | done | M2-RUN-01 | now | Validated comparison JSON and Markdown |
| M2-PILOT-01 | P0 | done | M2-SUMMARY-01 | now | Native pilot and bounded interpretation |
| M3-DESIGN-01 | P1 | done | M2-PILOT-01 | user requested planning | Document the bounded RF pilot; no implementation evidence implied |
| M3-ENV-01 | P1 | done | M3-DESIGN-01 | explicit instruction to start M3 | Verified optional ML runtime and core-only compatibility |
| M3-DATA-01 | P1 | done | M3-ENV-01 | M3 implementation authorized | Reproducible labeled data, nested prefixes, held-out split and hashes |
| M3-SCHEMA-01 | P1 | done | M3-DATA-01 | M3 implementation authorized | Separate RF formats, bounded reader and executable fixtures |
| M3-WORKLOAD-01 | P1 | done | M3-SCHEMA-01 | M3 implementation authorized | Fresh bounded forest fit, prediction samples and quality evidence |
| M3-RUN-01 | P1 | done | M3-WORKLOAD-01 | M3 implementation authorized | Three serial cases, durable outcomes and thin run CLI |
| M3-REPORT-01 | P1 | done | M3-RUN-01 | M3 implementation authorized | Offline JSON/Markdown comparison with stage and quality semantics |
| M3-PILOT-01 | P1 | done | M3-REPORT-01 | M3 implementation authorized | Native repeated pilot, regression checks and learning record |
| M4A-SCOPE-01 | P1 | done | M3-PILOT-01 | user selected M4A | Freeze offline, beginner-first RF viewer scope |
| M4A-HTML-01 | P1 | done | M4A-SCOPE-01 | M4A implementation authorized | Self-contained interactive HTML and automated checks |
| M4A-REVIEW-01 | P1 | review | M4A-HTML-01 | report available | Owner accepted initial clarity; full chart/keyboard/accessibility/novice walkthrough remains unverified |
| DOC-ALIGN-01 | P1 | done | M4B implemented; D1/G1 owner approval | explicit docs-only authorization | Repaired ownership/navigation, conditional routes, launcher ADR and status; see [audit](../docs/alignment/doc_align_01.md) |
| CNN-EXPERIMENT-01 | P1 | done | DOC-ALIGN-01 | owner authorized implementation 2026-10-20 | Configurable CPU CNN, reproducible data and trustworthy comparisons |
| RELEASE-01 | P0 | review | M2-PILOT-01 | release candidate | Clean reproduction and evidence bundle |
| SUBMIT-01 | P0 | backlog | RELEASE-01 | before submission, explicit user action | Current rules/form review and user-controlled entry |
| VERIFY-01 | P0 | backlog | SUBMIT-01 | organizer request or charter verification checkpoint | Frozen release and verification response preparation |

### M0-BASE-01

Outcome: establish what actually works and preserve the starting point without rebuilding it.
Read: charter evidence workflow, README, tests guide, discovery design. Expected edits:
diary/evidence records and this task's status; Python only if a demonstrated baseline defect
requires a separate scoped repair. Preserve notebook/early prototype and prior evidence.
Acceptance: record revision/changes, selected Python and package versions including psutil,
run existing full checks and a tiny CLI run, retain native snapshot/JSON and sanitized copy,
create session/usage-ledger conventions and backup location. Record pre-competition material
honestly. Surface evidence is conditional on availability and never invented.
Command: `python -m hardware_benchmark --rows 128 --columns 128 --seed 42 --output-dir benchmark_results`.
Expected: one new schema 1.0 report, status 0 for successful CPU work; partial discovery is
visible. Reuse prior evidence only when revision/environment and scope are demonstrable.
Stop: no reader, backend install, or clean-environment rebuild required here; release owns that.

### M1-CONTRACT-01

Outcome: executable fixtures make the [R1 contract](../src/hardware_benchmark/reports/reports_design.md#r1-reader-contract)
unambiguous. Expected edits: report fixtures/provenance, fixture tests, contract corrections
only if an actual compatibility issue is found. Read current RunReport/BenchmarkPayload
and discovery validator. Acceptance: one sanitized native success fixture; controlled
benchmark-error and partial-discovery fixtures with simulated provenance clearly labeled;
field/rule-to-test-case table including boundaries. Do not induce real OOM for a fixture.
Check: `python -m pytest tests/unit/test_report_fixtures.py -q` (create in this task).
Native provenance sidecars stay outside exact schema 1.0 objects. No validator implementation
or schema migration. Mark new reader policy as planned behavior until its tasks pass.

### M1-VALIDATE-01

Outcome: supported decoded records become typed validated reports; malformed records fail
with useful field paths. Expected edits: `reports/validation.py`, report tests, and only
minimal shared validation extraction if needed. Reuse authoritative discovery validation.
Acceptance: every R1 invariant, success/error relationships, boundary limits, summary
consistency, request/result agreement, no mutation/coercion, and malformed nested fields.
Check: `python -m pytest tests/unit/test_run_report_validation.py -q`.
Stop: no file I/O, rendering, CLI migration, benchmark execution, or schema changes.

### M1-READ-01

Outcome: a saved report loads without discovery, benchmark, network, or source writes.
Expected edits: `reports/reader.py`, reader tests. Acceptance: bounded bytes and nesting,
UTF-8/JSON errors, duplicates/non-finite constants, schema failures, filesystem errors,
source immutability, and round-trip from the current writer. Use R1's error/limit policy.
Check: `python -m pytest tests/unit/test_report_reader.py -q`.
Stop: no Markdown, repairs to old files, format conversion, or general session reader.

### M1-MARKDOWN-01

Outcome: validated records explain the run offline. Expected edits: `reports/markdown.py`,
golden fixtures, renderer tests. Acceptance: success/error/partial hardware cases; raw
samples and existing summary units; unknowns and warnings; escaped table/HTML characters;
fixed renderer version; identical bytes for identical input. Preserve sample/warning order.
Check: `python -m pytest tests/unit/test_report_markdown.py -q`.
Stop: no fresh timestamps, network, speed rankings, UI, or derived facts absent from JSON.

### M1-EXPORT-01

Outcome: export an existing JSON file using the CLI contract in R1 without rerunning work.
Expected edits: CLI dispatch, export integration tests, README, evidence. Acceptance:
existing flag-only invocation/help still works; new export works; output collision and
malformed source fail without modifying source/existing output; stdout mode is deterministic.
Check: `python -m pytest tests/integration/test_report_export.py tests/integration/test_run_report.py -q`.
M1 gate: full checks plus a real saved-JSON-to-Markdown pair with exact command/revision.
Stop: no M2 execution until M1's acceptance is evidenced.

### M2 milestone discussion and boundary

User request on 2026-10-18: update planning first, then discuss the next milestone before
implementation. That discussion was completed before implementation, and the user then
authorized all four M2 tasks and their acceptance tests/native pilot. The agreed
128/512/1024 preset is W1 policy v2.
All four tasks are now accepted; the linked M2 evidence records checks, artifacts and limits.

User-visible outcome: run one fixed three-case CPU size comparison and read a saved
comparison explaining timings, conditions, failures and limitations. W1 in the benchmark
design owns exact cases and semantics; do not introduce a second specification here.

The discussion established the preset's pipeline-validation role and report experience.
Cases alone were not milestone completion: runner, summary and native pilot acceptance
were required and are now evidenced. An inconclusive timing trend remains acceptable;
missing cases or lost evidence do not satisfy the contract.

M2 is complete; the subsequent user-selected M3 design covers a bounded CPU training
pilot independently of GPU feasibility. Keep release preparation protected. No GUI, actual ML workload,
adaptive capacity search, hard timeout, server, or predictor is added by M2.

### M2-CASES-01

Outcome: freeze three small size cases under the [W1 contract](../src/hardware_benchmark/benchmarks/benchmark_design.md#w1-comparison-contract).
Expected edits: minimal typed case/manifest definitions and tests, not a universal plan language.
Acceptance: stable IDs, complete configs, fixed order/seed/policy, budget preflight, distinct
comparison versus run identity, explicit rejection/no-report semantics and metadata provenance.
Check: `python -m pytest tests/unit/test_comparison_cases.py -q`.
Stop: no native measurements, shape expansion, worker supervisor, or new workload mathematics.

### M2-RUN-01

Outcome: serial execution retains a record of every requested case. Expected edits: small
comparison runner/CLI wiring and tests. Reuse current workload and writer unchanged.
Acceptance: validated cases run, rejected ones have manifest reasons without fake run JSON,
returned success/error reports remain immutable, interrupted/failed persistence is visible,
later cases never overwrite earlier attempts. Unexpected programming errors still surface.
Check: `python -m pytest tests/integration/test_cpu_comparison.py -q`.
Stop: no automatic resume, adaptive shape shrinking, GPU, or session schema replacement.

### M2-SUMMARY-01

Outcome: saved reports produce a size-response table with failed cases visible. Expected
edits: report comparison services/tests and README. Acceptance: W1's varied axis is allowed;
held-fixed mismatches are separated; malformed reports never contribute; JSON/Markdown are
deterministic from the same saved manifest/reports; all samples remain in source artifacts.
Check: `python -m pytest tests/unit/test_comparison_summary.py -q`.
Stop: no machine ranking, invented placement, theoretical FLOPS, or universal score.

### M2-PILOT-01

Outcome: distinguish a working comparison pipeline from convincing scaling evidence.
Run the three specified cases in three separately identified comparison runs on one host.
Record duration, sample distributions and between-run variability, conditions and command.
If timing is too short/noisy, label it inconclusive; propose a bounded revised policy/preset
in a decision record rather than silently changing defaults or asserting a trend.
Acceptance: original reports, summary, interpretation, and reproducibility instructions.
M2 gate: full checks and one reproducible native comparison; an honest inconclusive result
is acceptable. A speedup or monotonic size/latency relationship is not required.
Stop: no unbounded repeat-until-good measurement. Surface repetition is optional.

### RELEASE-01, SUBMIT-01, VERIFY-01

RELEASE-01: reproduce install, CPU run, reader/export and comparison in a clean environment;
retain dependency identities, supported-platform matrix, sanitized examples, failures,
rights/provenance, diary/AI usage evidence and backups. Prepare Swedish story, 1-10 permitted
images and optional video per charter. Include the authoritative contracts needed by a
fresh checkout or evidence bundle; verify ignored planning files are not silently missing.
Keep private raw evidence separately backed up. Publication/licensing is an explicit
decision, not implied by reproduction. Run full checks. No optional feature blocks this gate.

SUBMIT-01: recheck official rules/form, eligibility and charter deadlines; user reviews
content and explicitly authorizes submission. Preserve confirmation and exact frozen assets.
Do not treat submission as a benchmark upload endpoint or infer authority to contact others.

VERIFY-01: preserve frozen behavior, prepare organizer-requested evidence/code with traceable
changes and the charter's response deadlines. Monitoring/messages require explicit authorization.
Dates and official obligations are owned by the charter, not duplicated here.

## M3 in plain language: train, predict, evaluate

We will train the same small random-forest recipe on three amounts of data, then ask
each fitted model to classify the same held-out examples. The report will show training
time, prediction latency, accuracy against a simple baseline, and failures. This tests
a real ML lifecycle without introducing GPU dependencies or a hardware predictor.

**Status:** implemented and accepted on 2026-10-19 after the user explicitly requested full M3 implementation.
Evidence: [M3 acceptance record](../diary/sessions/2026-10-19-m3.md).
The [M3 contract](../docs/m3_random_forest_design.md) owns the exact proposed recipe,
timing, resource, report and quality rules. The [design record](../diary/sessions/2026-10-18-m3-design.md)
records the earlier design-only boundary, superseded by the implementation request on 2026-10-19. M3 remains P1; all existing P0 release gates are preserved.

The starting pilot uses 1,024 / 4,096 / 16,384 training rows with 16 fixed features,
32 trees of maximum depth 8, one requested forest job, and a fixed 2,048-row evaluation
set. Full model parameters, seeds, learnable label rule, data hashes and measurements
are specified once in the linked contract. Rows grow; feature count does not. The
model builds trees, not gradient-descent epochs. Training produces one sample per trial;
five prediction calls reuse that trial's fitted model. Three separate native invocations
provide nine fresh fits. No fitted-model serialization is required for this milestone.

**Reuse:** retain existing discovery/validation, strict exclusive JSON writing, timing
statistics and Markdown escaping/units. Follow M2's plan/attempt/failure preservation
pattern. Its specific BenchmarkConfig, NumPy payload, fixed-case validator and schema
1.0 reader are not generic ML components. Add separate RF types/commands; keep original
commands, reports and tests compatible. The contract includes an exact reuse map.

### M3-DESIGN-01

Outcome: this execution plan and linked recipe/measurement contract, reconciled with
the charter and area designs. Evidence is document/link/dependency validation, not
code, installed-runtime support or native training results. Completed by this planning
task. Stop: no package changes, dependency installation, model fitting or benchmark runs.

### M3-ENV-01

Purpose: establish a usable optional CPU ML runtime before building on assumed support.
Read: M3 runtime/reuse contract, pyproject, main design, coding contract and test guide.
Expected edits: optional `ml` extra, a narrow lazy runtime boundary, dependency/provenance
notes and tests. Check actual interpreter architecture; select exact verified Python,
scikit-learn, SciPy and NumPy versions/builds. Use a separate compatible environment if
needed without replacing the working core environment. Pin pilot identities and record
supported installation instructions; do not claim all Python 3.12+ or Windows ARM builds.
Acceptance: tiny real fit/predict feasibility; missing/incompatible ML dependency has an
actionable outcome; core imports/legacy commands/offline readers do not import sklearn;
core tests pass without the extra; ML tests must not silently skip in acceptance runs.
Check: `python -m pytest tests/unit/test_ml_runtime.py -q`.
Evidence: `diary/sessions/2026-10-19-m3.md`, exact dependency versions and probe result.
Stop: no full-size suite or broad backend adapter. Timebox initial compatibility work
to one focused session; unresolved support is a blocker with a concrete next action.

### M3-DATA-01

Purpose: make data volume the deliberate variation while holding the learning problem fixed.
Read: M3 generated-data contract and datasets design. Expected edits: a small typed recipe
and generation/preparation functions in datasets/, with tests; no universal dataset registry.
Acceptance: nested training prefixes; independent fixed held-out stream; exact target rule;
both classes; no cross-split overlap; float32 contiguous features and separate targets;
canonical hashes/metadata; byte preflight before allocation; explicit copies; no mutation
or fitting on evaluation data. Tiny configurable helpers may support tests, but alternate
sizes must not masquerade as the public fixed policy.
Check: `python -m pytest tests/unit/test_rf_dataset.py -q`.
Tests: reproducibility, prefix/hash identity, changed seeds, shape/type/finite/label errors,
known target examples, class counts, leakage and budget rejection before generation.
Evidence: data contract fixtures and session note. Stop: no sklearn training or downloads.

### M3-SCHEMA-01

Purpose: define what an RF result means before timing or writing it.
Read: M3 report contract, R1 policies and existing M2 outcomes. Expected edits: RF typed
plan/trial/manifest records, pure validation, bounded offline reader and controlled fixtures
with explicitly simulated provenance. Freeze exact fields, digest encoding, units and
success/error/partial relationships; preserve all legacy formats without optional-key drift.
Acceptance: stage completeness, phase/reason, structural bounds, timing counts/statistics,
metrics/confusion arithmetic, IDs/references, dataset identity and requested/resolved
agreement; invalid input cannot contribute metrics. Expected failure stages retain earlier
valid evidence. Unknown versions, duplicate keys, nonfinite/bool numeric data, oversized
files/depth/strings, duplicate IDs and escaping references fail visibly.
Check: `python -m pytest tests/unit/test_rf_report_validation.py tests/unit/test_rf_report_reader.py -q`.
Evidence: field-to-test map and simulated fixtures. Stop: no fit, model loading or CLI runs.
Reader tests must run without the ML extra; only extract truly reusable parsing helpers
with existing R1/M2 regressions. Do not reinterpret saved NumPy reports as RF results.

### M3-WORKLOAD-01

Purpose: measure one fresh train/predict/evaluate trial honestly.
Expected edits: bounded RF workload in benchmarks/, using M3 data/types and runtime boundary.
Acceptance: exact parameters; fresh estimator/seed; one fit without training warmup;
distinct preparation/init/fit/predict/evaluate boundaries; prediction warmup then five
samples; every output checked outside timing; completed stages retained after expected
failure; quality kept separate from runtime validity. Record actual tree structure and
train-majority baseline, accuracy and confusion matrix with no held-out tuning.
Check: `python -m pytest tests/unit/test_rf_workload.py -q` (real ML cases included).
Tests: fake-clock phase boundaries; estimator reset/no continuation; real tiny fit and
direct-API parity; NaN/wrong classes/probability shape/sum/repeat disagreement; metric
arithmetic, input immutability and bad-quality warnings. Enumerate expected exception
boundaries; propagate coding errors. No performance thresholds or requirement that accuracy
increase with size. Stop: no sweep framework, model serialization, GPU or time-to-quality loop.

### M3-RUN-01

Purpose: preserve the complete requested three-case experiment and its failure coverage.
Expected edits: small RF orchestration in experiments/ and thin `compare-rf` CLI.
Acceptance: plan saved before work; all-case preflight; unavailable/rejected cases visible;
serial case order and fresh estimator each time; separate session/case/trial identities;
each completed/partial trial saved before next case; immutable files; write failure stops
further work; interruption and abrupt termination have truthful retained artifacts.
Check: `python -m pytest tests/integration/test_rf_comparison.py -q`.
Tests: order, every requested case accounted for, missing runtime, expected model error,
invalid result, partial stages, interruption, write failure/collision, duplicate identities,
unrelated programming-error propagation and legacy CLI compatibility. No automatic retry,
resume, shape shrinking or pretend hard timeout. Evidence: controlled integration artifacts.

### M3-REPORT-01

Purpose: explain both performance and learning quality from saved evidence.
Expected edits: RF grouping/rendering and `summarize-rf`, README instructions and example.
Acceptance: deterministic JSON/Markdown, readable stage-specific timings and quality/baseline,
raw samples, visible failures/coverage, correct units and valid low-quality results retained.
Training size/digest and learned structure may vary; fixed evaluation identity, recipe,
parameters, timing and environment mismatches must be separated with reasons. Offline
export must not import sklearn, fit, discover hardware or overwrite evidence/output.
Check: `python -m pytest tests/integration/test_rf_comparison.py -q`.
Summary/export cases share the comparison integration module to reuse controlled artifacts.
Tests: matching/changed conditions, bad-report isolation, escaping, samples versus trials,
source immutability, repeat-byte determinism, collisions and missing ML dependency.
Evidence: reviewed simulated report and documentation. Stop: no charts/UI, overall score,
model serialization, pooled cross-model timings or hardware-performance predictions.

### M3-PILOT-01

Purpose: establish real runtime behavior and basic synthetic learning evidence.
Run three separate fixed-preset invocations on one recorded supported host; preserve all
nine trial artifacts, command/source/dependency hashes, model/data identities and conditions.
Interpret fit timing and within-model prediction distributions separately; report between-
invocation variability and all accuracy/baseline deltas. Apply the contract's quality-review
rule: failures remain evidence, with diagnosis or explicit decision rather than repeat-until-good.
Acceptance: full tests with ML tests actually executed, strict Pyright, Ruff lint/format;
core-only environment legacy tests and RF offline export; native RF report round-trip and
byte-identical offline regeneration. No second host or accelerator required. Preserve M2
evidence; do not rerun its stress workloads unnecessarily.
Evidence: `diary/sessions/2026-10-19-m3.md`, immutable native artifacts, hashes, limitation
statement and a short learning note. A useful report must not imply one fit is a distribution
or that higher training accuracy guarantees generalization. Stop after M3 acceptance;
revisit release preparation and any later model/parallelism branch separately.

### M3 completion and roadmap relationship

M3 completes only when all seven implementation gates above have accepted evidence.
Drafting this design completes only M3-DESIGN-01. A dependency check or passing mocked
tests alone is not native ML evidence. Partial work never changes M0-M2 completion.
If capacity/runtime prevents completion, explicitly defer M3 and keep P0 releasable;
an included M3 feature must satisfy its own acceptance before being advertised as supported.

This selected RF pilot elaborates the earlier TRAIN-CONTRACT-01 / TRAIN-SLICE-01 roadmap
ideas; those labels are cross-references, not duplicate tasks to execute. MODEL-01 remains
a separate pinned-artifact inference branch and is no longer the immediate recommendation.
H1-H5, alternative shapes/features, SGD models, neural networks and GPU comparisons remain
deferred. A new model must declare its own input signature, work budget and learning method;
M3's row counts/depth caps cannot automatically become universal defaults.

## Optional branches and activation gates

All rows initially have status `deferred`. Activation requires an explicit scoped task
and capacity decision; P0 must remain protected. Expand only the selected branch into a
ready task contract before implementation. Area documents retain technical detail.

| ID | Priority | Entry gate | Completion branch |
| --- | --- | --- | --- |
| GPU-SPIKE-01 | P1 | Stable M1/M2 or explicit protected spike; backends design | Native AMD-compatible success with placement/reference evidence OR documented rejection after timebox; rejection does not require adapter tests |
| MODEL-01 | P1 | Stable M1/M2; datasets/benchmark designs | One pinned CPU inference model with input/output checks, startup/warm timing and provenance; GPU success not required |
| VIEW-01 | P1 | Selected first slice is M4A above; remaining extensions deferred | Read-only offline viewer using shared report services; no new computation/autorun |
| DATA-INDEX-01 | P1 | Demonstrated query/course need; reports design | Rebuildable index from immutable JSON, tested failure isolation |
| PREDICT-DECISION-01 | P2 | MP charter date/capacity review | Audited data/generalization/evaluation strategy plus authorize one branch OR explicit deferral; training is a separate task |
| NPU-01 | P1 | Actual hardware/runtime access and suitable model | Native placement/correctness evidence OR defer; no assumed NPU |
| ORCHESTRATE-01 | P1 | M2 shows repeated concepts; experiments design | Useful typed orchestration extracted without a universal framework |
| WORKER-01 | P1 | Risky native execution or long-suite need | Bounded supervised workers, cancellation/cleanup tests; standalone bounded feasibility probe allowed before framework |
| SESSION-01 | P1 | Demonstrated incremental-session need; reports design | Versioned session/attempt artifacts and recovery without rewriting schema 1.0 |
| PUBLISH-01 | P2 | Explicit consumer/API agreement; publishing design | Preview, idempotency, bounded transfer and receipts; separate authorization to deploy/send |

PREDICT-DECISION-01's checkpoint can record deferral before data/implementation readiness;
it must not wait behind a blocked GPU branch. Optional branches do not form a serial chain.
The user selected and subsequently authorized the completed M3 random-forest pilot.
MODEL-01 remains an independently useful pinned-artifact inference branch, deferred until
separately selected and scoped; GPU success is not a prerequisite. The CPU
size experiment alone is not ML. Before activation choose one task/model, immutable artifact
and licensing, supported runtime/Python environment, input recipe, correctness criterion,
startup/warm timing boundaries, budgets and report compatibility. Expand the task with
focused tests and a native demo; do not silently generalize schema 1.0.

VIEW-01 should first choose the lightest useful saved-report presentation (static local
HTML or optional interactive viewer), sharing existing validated report services. Run
controls, automatic report opening and submission controls are separate scoped decisions.

### Longer-term product and learning gates

All following branches are deferred, P2, and cannot delay RELEASE-01. The charter's
product gates own rationale; these rows retain the future work without creating a
second required queue. Expand only an explicitly selected branch into a task contract.

| ID | Entry gate | Outcome and stop boundary |
| --- | --- | --- |
| COMMUNITY-01 | Named operator/consumer, stable report export, hosting/data-policy decision | Agreed ingestion/validation, deduplication, compatibility grouping and coverage contract; no assumed SweClockers adoption or deployment |
| RETRAIN-01 | Accepted narrow predictor and versioned data/evaluation contract | Reproducible retraining, evaluation-based model promotion and recoverable previous model; no automatic promotion merely because data arrived |
| LEARN-01 | Stable measured workload and a chosen learning question | One notebook importing package APIs, explaining methodology and limitations with reproducible examples; no copied production engine |

PUBLISH-01 remains the client branch; COMMUNITY-01 describes the receiving service and
data policy. RETRAIN-01 depends on an accepted predictor implementation, not merely a
completed PREDICT-DECISION-01 audit. Gaming remains a charter-level future direction.

## Task contract and handoff maintenance

New ready tasks need ID/status/priority/trigger, dependencies, user-visible outcome,
required context, expected edit areas, invariants/non-goals, concrete acceptance cases,
focused verification command, evidence destination and stop boundary. Avoid specifying
private helper names unless callers/tests need an agreed interface. Keep the behavior
contract in its owning design and link it; do not maintain two independent specifications.

Task completion evidence lives in the diary; queue status links to that record. Completed
tasks are not automatically invalidated by every unrelated commit, but relevant changes
require revalidation. Update readiness/status only when evidence warrants it. Archive
superseded plans with a dated reason; never rewrite historical failure evidence.

## Release gate

All P0 acceptance must be done with evidence. Deferring a P0 task does not satisfy it.
Only an explicit user scope decision reflected in the charter can change the required
release. Optional branches need their own acceptance only if included in the release.
The release must distinguish measured/predicted/simulated/unknown results, preserve JSON,
reproduce Markdown/comparisons, and retain competition evidence and frozen artifacts.

## Dataset-suite research gates (2026-10-18 clarification)

The [suite contracts](../src/hardware_benchmark/experiments/suites_design.md) preserve H1-H5
intent; [main vocabulary](../src/hardware_benchmark/main_design.md#experiment-vocabulary-and-ownership-contract)
maps the new wording to case/attempt/session. This is a future branch of the single queue,
not a parallel execution plan. Research rows below remain `deferred`, priority P1 after
P0 protection, unless separately activated. The selected RF interpretation of
TRAIN-CONTRACT-01/TRAIN-SLICE-01 is scheduled through M3 above; broader variants remain
deferred. M2 and the selected M3 RF slice are complete with linked acceptance evidence.
No code, native measurement or milestone completion is claimed by documentation alignment.

| ID | Dependencies / activation inputs | Outcome and stop boundary |
| --- | --- | --- |
| TRAIN-CONTRACT-01 | M2 evidence; branch/capacity decision; choose synthetic task, model, framework and fixed-work mode | Freeze dataset/learning/lifecycle recipe, metrics and compatibility decisions; no runtime install or broad engine |
| TRAIN-SLICE-01 | TRAIN-CONTRACT-01; supported CPU environment; bounded worker if hard timeout required | One generated labeled dataset, resettable model training/evaluation/prediction trial and saved evidence; no predictor or GPU prerequisite |
| H1-CAPACITY-01 | M2; chosen workload; WORKER-01 before hard timeout claim; TRAIN-SLICE-01 only for training claims | Bounded size search, trial/session budget accounting, largest-tested reporting and failure evidence; W1 remains unchanged |
| H3-SHAPE-01 | M2; chosen workload/data recipe; TRAIN-SLICE-01 for training variants | Equal-entry tall/square/wide cases with model/work confounders recorded; no ragged/layout expansion |
| H2-CONCURRENCY-01 | M2; worker isolation/cleanup and combined-memory preflight; selected job workload | Same fixed job set serial versus concurrent with parent/child evidence; partitioning is separate |
| H4-SPARSE-01 | Chosen sparse-capable workload/backend and representation/conversion contract | Matched logical dense/sparse cases with representation bytes and support evidence; streaming is separate |
| H5-TYPES-01 | Chosen workload; preparation/precision and evaluation contracts | Separate precision and controlled numeric/categorical cases, source/prepared metadata; no arbitrary type zoo |

Recommended research order is a minimal workload/data slice, then size/shape and same-job
concurrency, then sparse and mixed-type variants. This is a recommendation, not activation.
H3/H2 need not wait for an adaptive H1 engine if their bounded cases answer the question.
MODEL-01 inference remains independent; none of these gates authorizes the hardware predictor.

Before moving a row to ready, expand it using the existing task template: choose exact
model/task, sizes, resource defaults/enforcement, repetition/quality policy, evidence schema,
acceptance cases, verification command, and stop boundary. Unchosen model/framework or
quality thresholds are activation inputs, not invitations for agents to invent user choices.
Use the suite owner's acceptance requirements; do not require the expected trend to occur.
If changing P0 or a public/schema contract, record the explicit decision in its owner first.

## Selected M4 user-experience milestone (2026-10-19)

The user authorized M4A implementation: post-benchmark presentation first, no network
hooks, beginner-friendly explanations with efficient controls and expandable technical
detail. M4B guided benchmark execution was subsequently authorized; see its contract below. The
[M4A contract](../docs/m4a_report_viewer_design.md) owns exact scope and future audience-based
iterations; [evidence](../diary/sessions/2026-10-19-m4a.md) owns checks and limitations.

M4A-SCOPE-01 / done: self-contained HTML from one existing M3 RF comparison, no new runtime
dependencies. Markdown/JSON remain permanent evidence. This is the selected VIEW-01 slice,
not a second parallel task queue. CPU HTML, collections and run controls are later work.

M4A-HTML-01 / done: export CLI, chart metric/statistic/group/size controls, raw prediction
samples, baseline, persistent all-outcome table, progressive explanations and safe offline
embedding. Check `python -m pytest tests/integration/test_rf_html.py -q`, then full gates.

M4A-REVIEW-01 / review: implementation and saved-data export have historical automated
evidence. Project Maintainer subsequently approved initial clarity and reported that the working
launcher/report experience works well. This is positive owner feedback, not a complete
chart-interaction, novice-comprehension or accessibility review. Historical browser-policy
limits remain in the diary; no new GUI automation is requested. RELEASE-01 remains ready.

## Selected M4B desktop workflow — 2026-10-19

Project Maintainer explicitly authorized the full no-terminal journey. This selected extension of M4
keeps the M3 workload and M4A HTML service. The [desktop contract](../docs/m4b_desktop_design.md)
owns exact behavior; [the evidence record](../diary/sessions/2026-10-19-m4b.md) owns acceptance.
This supersedes M4B's earlier deferral and the broad V2 dependency suggestion; only the
bounded single-child supervisor is activated, not a universal orchestration framework.

Acceptance: Starting from the documented installation, a person can launch the application,
complete the default benchmark, find all three report formats, and understand whether the
run succeeded—without using a terminal.

| ID | Status | Outcome |
| --- | --- | --- |
| M4B-SCOPE-01 | done | Portable private Windows preview, default RF preset, lifecycle and output contract |
| M4B-RUN-01 | done | Responsive native window, one child, stage progress, cancel/stop and explicit outcomes |
| M4B-REPORT-01 | done | Shared HTML/Markdown/JSON in unique dated folders; preserved evidence and logs |
| M4B-PACKAGE-01 | done | Bundled runtime, source identity, ZIP checksum and terminal-free quickstart |
| M4B-VERIFY-01 | done | 424 tests and static checks; extracted final worker passed all three cases; final visual review deferred by user |

Focused verification: `python -m pytest tests/unit/test_desktop_session.py
tests/unit/test_desktop_controller.py tests/integration/test_desktop_worker.py -q` (one command).
Then full milestone gates and packaged walkthrough. Stop after the accepted local workflow;
additional workloads, signed/public distribution and expanded hardware methodology require
their own scoped decision. RELEASE-01 remains the next separate ready task.

M4B verification scope was revised by Project Maintainer on 2026-10-19: finish the existing starting
interface, provide README/command instructions, and avoid further desktop automation or
extensive window testing. Earlier packaged windows completed real runs; the final bundle
was checked through its worker without opening the GUI. M4B implementation is complete
under that scope. The original end-to-end user journey remains the manual review scenario;
no final-build visual, screen-reader, clean-machine or Linux/macOS acceptance is claimed.

## DOC-ALIGN-01 owner decision — 2026-10-19

D1 was read-only; Project Maintainer then approved D2 documentation changes and retaining the current
launcher until a demonstrated need justifies change. [ADR-0001](../docs/decisions/ADR-0001-launch-interface.md)
owns that choice. Focus first on realistic/useful tested-machine benchmark evidence and
complete UX/reports. Aggregation and prediction follow adequate data and a mature benchmark.
User stories and research notes remain proposed inputs, not another task queue.

The charter already owns M5 as competition release preparation. The conversation's
informal M5A/M5B review/repetition labels do not redefine it: the review is DOC-ALIGN-01;
independent repetitions need a separately authorized task. H1-H5 remain deferred.
See the [documentation map](../docs/documentation_map.md) and [audit](../docs/alignment/doc_align_01.md).

### CNN-EXPERIMENT-01

Owner authorized implementation after clarifying CNN/gradient-descent/generated-data intent.
One bounded stage; [contract](../docs/cnn_experiment_design.md) owns scope and acceptance.
Expected edits: CNN-specific dataset/workload/plan/runner/report/CLI modules, tests,
example plan, commands and evidence. Preserve legacy CPU/RF behavior and formats.
Acceptance: numerical gradients and learnable data, reproducible seeds/hashes,
strict bounded preview, fresh independent trials, declared axes, durable incomplete
coverage, offline reports; full pytest/Pyright/Ruff plus native source CLI evidence.
Stop before desktop controls, packaged CNN execution, accelerator/framework backends,
hard supervision or a broader experiment engine. Next ready task remains RELEASE-01.

Status: done. [Acceptance evidence](../diary/sessions/2026-10-20-cnn-experiment-01.md):
455 tests passed; Pyright/Ruff/diff checks passed; four real Windows CPU trials,
byte-identical offline export and legacy CPU CLI smoke passed. No packaged CNN
execution, other-host verification or broader US6 completion is claimed.

## Selected milestone: configurable experiments with trustworthy comparisons

Owner: Project Maintainer. Priority: P1. Selected 2026-10-20. CE-DESIGN-01 was planning-only;
the owner subsequently authorized CE-PROFILE-01 and CE-RUN-01, now complete. [Milestone contract](../docs/configurable_rf_experiments_design.md)
owns requirements and the fixed-assumption audit. No production change or implementation
acceptance is implied by planning completion. P0 RELEASE-01 remains ready; SUBMIT-01,
VERIFY-01, M4A-REVIEW-01 and wider M4B review remain outstanding. CNN-EXPERIMENT-01
is separate completed source-CLI work, not acceptance of this RF/desktop/package milestone.

| ID | Priority | Status | Depends on | Trigger | Outcome |
| --- | --- | --- | --- | --- | --- |
| CE-DESIGN-01 | P1 | done | DOC-ALIGN-01 | explicit planning-only instruction | Fixed-recipe audit, bounded RF design, ordered tasks and documentation checks |
| CE-PROFILE-01 | P1 | done | CE-DESIGN-01 | owner authorized; evidence below | Typed versioned RF profiles, resolved plans, wire fixtures and bounded preview |
| CE-RUN-01 | P1 | done | CE-PROFILE-01 | owner authorized; evidence below | Shared fresh-trial runner and supervised durable six-slot lifecycle |
| CE-REPORT-01 | P1 | done | CE-RUN-01 | owner authorized offline reporting including HTML | Strict offline import, compatible aggregates, JSON/Markdown and incomplete recovery |
| CE-HTML-01 | P1 | review | CE-REPORT-01 | owner authorized offline reporting including HTML | Interactive offline trial variation and coverage using report-owned data |
| CE-CLI-01 | P1 | done | CE-HTML-01 source complete; browser review remains open | owner explicitly authorized CLI stage | Public profile/preview/run/export commands through shared services |
| CE-DESKTOP-01 | P1 | review | CE-CLI-01 | owner authorized desktop profile stage | Load/save/preview/custom-run controls; unchanged default journey |
| CE-PACKAGE-01 | P1 | done | CE-DESKTOP-01 source complete; manual review retained | owner authorized packaging/acceptance | Companion console executable and native extracted CLI/worker evidence |
| CE-ACCEPT-01 | P1 | review | CE-PACKAGE-01 | owner authorized acceptance; manual UI/browser gaps remain | Six-trial source/packaged/GUI acceptance, full regressions, evidence and remaining-gap review |

### CE-DESIGN-01

Done: [planning evidence](../diary/sessions/2026-10-20-ce-design-01.md). Source inspection
only; no new benchmark, packaged or simulated execution evidence. Stop after design,
ownership links, dependency/status/link checks and diff review. Next feature task is
CE-PROFILE-01; no implementation task is activated by this planning request.

### CE-PROFILE-01

Done: [execution-stage evidence](../diary/sessions/2026-10-20-ce-execution-01.md). Source services and native source-worker pilot accepted; no packaged/UI claim.

Outcome: users can save/reload an RF profile and inspect six resolved slots without fitting.
Read: milestone typed-record/bounds/compatibility sections; dataset, experiment and report contracts.
Expected edits: RF-specific types/parser/resolver/profile storage; new schema fixtures/tests.
Freeze exact profile/plan/trial/manifest fields and invariants before producer work.
Summary fields are frozen in CE-REPORT-01 before its producer (execution-slice scope clarification).
Acceptance: full explicit fixed recipe; allowed-size subset and 1-3 trial limits; stable semantic
hashes/identities/order; no profile-name path injection; unknown keys/versions/duplicates/bool/
nonfinite/oversized input rejected; preview capabilities/estimates/no data allocation or fitting;
immutable snapshot and edit-after-preview contract; outside-bundle storage and collision handling.
Check: new focused profile/schema/preview tests plus Pyright/Ruff; old wire fixtures still pass.
Stop: no execution, UI, public commands or packaging; service calls and fixture producers suffice.

### CE-RUN-01

Done: [execution-stage evidence](../diary/sessions/2026-10-20-ce-execution-01.md). Source services and native source-worker pilot accepted; no packaged/UI claim.

Outcome: shared service executes one resolved plan with fresh RF fits and all slot outcomes.
Expected edits: bounded RF dataset/workload adaptation, experiment runner and reusable child
supervision/worker dispatch; retain thin legacy fixed-recipe wrappers and v1 serialization.
Acceptance: common immutable pools once, prefix/held-out hashes, fresh fixed-seed model per trial,
exact timings, round-major order, plan-before-work, immutable trial-before-next, six visible slots,
capability rejection, cancellation/force-stop/crash/write failure and partial-stage retention.
Check: workload/runner/fake-clock/fault-injection/owned-child tests; legacy RF/desktop regressions,
Pyright/Ruff. Label simulated process tests; any source child pilot is separate evidence.
Stop: no new UI, HTML or public CLI; missing runtime never triggers install/fallback.

### CE-REPORT-01

Done: [reporting evidence](../diary/sessions/2026-10-20-ce-report-01.md). Strict offline import, recovery, aggregates and deterministic JSON/Markdown accepted.

Outcome: saved sessions yield authoritative typed summary, JSON and Markdown offline.
Expected edits: freeze exact summary fields; new exact readers/validators, safe references/recovery and RF summary/statistics.
Acceptance: arithmetic fixtures for n/N and sample SD/null n<2, one prediction median per trial,
compatibility reasons, dataset/identity/digest checks, invalid/partial/missing slots visible,
recovery after interrupted worker, quality warnings retained, no source writes/ML imports.
Check: reader/summary/golden tests plus all saved-report compatibility tests and Pyright/Ruff.
Stop: no browser rendering, cross-session rankings, confidence intervals or data migration.

### CE-HTML-01

Review: [HTML evidence and gap](../diary/sessions/2026-10-20-ce-report-01.md). Source/DOM-double checks and static SVG visual inspection pass. Browser file-URL policy blocked native page review; owner can open the local example for browser, keyboard and narrow-screen checks. CLI subsequently authorized separately; browser review remains open.

Outcome: local HTML reveals between-trial fit variation and within-trial prediction samples.
Expected edits: RF experiment HTML adapter/assets and browser/JS fixtures, M4A extension notes.
Acceptance: all six rows visible; size/group filters affect charts only; individual points,
descriptive summaries and raw records; no-JS table/keyboard labels; escaped bounded data;
no network calls; deterministic export; JS does not recompute statistical/comparison policy.
Check: HTML integration, JS chart checks and accessibility-oriented browser walkthrough;
explicitly record what was automated versus visually/human reviewed. Python changes need full
typing/lint/format checks. Stop: no application server or execution controls in HTML.

### CE-CLI-01

Done: [CLI source verification and native pilot](../diary/sessions/2026-10-20-ce-cli-01.md).
Owner explicitly authorized this stage despite the outstanding CE-HTML-01 browser review.
Source CLI acceptance does not close browser, desktop, packaging or release obligations.

Outcome: proposed rf-profile and rf-experiment commands become documented public interfaces.
Expected edits: thin CLI dispatcher/adapters, usage docs, end-to-end command tests.
Acceptance: create/validate/preview/run/export, JSON stdout/progress stderr, exit codes,
six-slot all-format output and offline regeneration; shared supervisor cancellation;
no silent overwrite and unchanged legacy arguments/defaults/readers. Test core-only offline
commands. Check focused subprocess CLI tests and a bounded source CLI pilot with provenance,
plus Pyright/Ruff. Stop: no claim of frozen executable support or GUI completion.

### CE-DESKTOP-01

Source implementation complete; review: [desktop-stage evidence](../diary/sessions/2026-10-20-ce-desktop-01.md).
Automated integration, full gates and bounded withdrawn-window native Tk six-trial flow pass.
Existing owner instruction limits extensive window automation; manual visual/keyboard/storage
dialog review remains. Packaging and the default bundle are not changed by this stage.

Outcome: separate Custom experiment flow saves/loads profiles, previews then runs a snapshot.
Expected edits: Tk controls, versioned request/session adapter and existing controller hooks.
Acceptance: default Start remains unchanged; only sizes/trials editable, fixed settings visible;
preview invalidated on edit; six-slot progress/cancel/stop/final files; same semantic plan and
report service as CLI; no numerical work in UI thread, duplicate starts rejected; user storage.
Check: controller/worker/UI adapter tests and bounded manual workflow; distinguish mocks from
native window review. Run appropriate typing/lint/format. Stop: no launcher replacement/server.

### CE-PACKAGE-01

Done: [native extracted dual-launcher evidence](../diary/sessions/2026-10-21-ce-package-01.md). Default and custom workers, console, cancellation, replacement and shared dependencies verified on the development machine. No clean-machine claim.

Outcome: GUI and companion console binary use the same code/runtime in a portable build.
Expected edits: console entry/build target, worker routing, manifests/notices/quickstart/tests.
Acceptance: extracted build in a spaced path/unrelated cwd; usable stdout/stderr/exit codes;
profile create/preview/run/export without installed source/Python; worker and force-stop route
to the correct frozen executable; hashes/runtime metadata and existing default bundle retained.
Check: build plus actual extracted console/worker smoke; keep native artifact hashes/logs.
Source-only or simulated frozen tests cannot close this task; record a concrete blocker if needed.
Stop: no publishing, signing service, installer deployment or platform-parity claims.

### CE-ACCEPT-01

Review: [acceptance matrix and remaining gaps](../diary/sessions/2026-10-21-ce-package-01.md). Source/extracted six-trial settings match, full gates pass, default behavior and old evidence preserved. Visible packaged-window/keyboard and normal-browser reopening remain manual; do not infer completion from worker checks.

Outcome: milestone acceptance is evidenced rather than inferred from individual components.
Run sizes 1024/4096 x three trials using one reusable profile through source CLI, extracted
console and desktop shared services; inspect six outcomes and variation in JSON/Markdown/HTML.
Compare configuration/data identities, not exact elapsed times. Preserve each session separately.
Verify default CPU/RF/desktop behavior, old exports, core-only readers, failure/cancel coverage,
full pytest/Pyright/Ruff and relevant JS checks. Retain exact commands, source/build/environment
identities, original artifacts/digests and bounded interpretation. Native GUI/browser checks
and packaged execution are separate evidence classes. Required review unavailable -> review,
with named gap/next action; never call mocks hardware verification. No second host required.
Update task/evidence only after these gates pass; then stop. RELEASE-01 remains the protected
release queue entry; do not submit/publish or start another feature from this acceptance task.

## CNN foundation design and implementation gates

The owner selected design only on 2026-10-21. The existing CNN-EXPERIMENT-01 remains
the implemented NumPy workload; these tasks add a separate PyTorch workload.
[Design](../docs/cnn_training_foundation_design.md) owns semantics;
[design evidence](../diary/sessions/2026-10-21-cnn-foundation-design-01.md) records limits.
Each backlog task requires explicit stage authorization as well as completed dependencies.
RELEASE-01 P0, M4 review and CE-ACCEPT/CE-DESKTOP/CE-HTML manual reviews remain open;
this sequence does not supersede them or authorize publication.

| Task | Priority / status | Dependencies | Deliverable and acceptance |
| --- | --- | --- | --- |
| CNN-FOUNDATION-DESIGN-01 | P1 / done | Named design request | Environment and official-runtime research, typed recipe, timing, packaging strategy, bounded acceptance and tasks; documentation checks only |
| CNN-RUNTIME-01 | P1 / done | Design; separate authorization | Isolated exact CPU dependency resolution, hashes/licenses, import/NumPy/backward/thread smoke; preserve RF environment; failure is a blocker, not fallback |
| CNN-PROFILE-WORKLOAD-01 | P1 / done | CNN-RUNTIME-01; separate authorization | Strict typed profile/resolution, synthetic data identities, 50-parameter model, fresh trials; numerical fixtures and six-trial learning gate |
| CNN-LIFECYCLE-01 | P1 / done | CNN-PROFILE-WORKLOAD-01; separate authorization | Immutable saved-plan child execution, atomic evidence, cooperative/forced cancellation and failure recovery; native bounded run |
| CNN-REPORT-CLI-01 | P1 / done | CNN-LIFECYCLE-01; separate authorization | Offline JSON/Markdown/HTML with observation-level statistics; thin sibling commands, tested status/stdout/path behavior and legacy compatibility |
| CNN-DESKTOP-01 | P1 / review | CNN-REPORT-CLI-01; separate authorization | Shared-service controls, per-user persistence, preview equivalence and worker progress; bounded UI review |
| CNN-PACKAGE-ACCEPT-01 | P1 / review | CNN-DESKTOP-01; separate authorization | New extracted dual-launcher build, six trials, RF regression, offline reopening/replacement/cwd/no-Python checks; full repository checks and honest platform/manual gaps |

The owner explicitly authorized the implementation stage on 2026-10-21/22, including
recipe revision after the failed learning gate. This supersedes the design-only stop for
the tasks above. [Implementation evidence](../diary/sessions/2026-10-22-cnn-implementation-01.md)
records source, tests, native controller and extracted dual-launcher acceptance separately.
CNN-DESKTOP-01/CNN-PACKAGE-ACCEPT-01 remain review only for visible GUI/browser/keyboard
acceptance; native worker/package checks passed on the development host. Clean-machine and
cross-platform support are unverified limitations, not claimed acceptance. Stop after this
implementation stage. RELEASE-01 and earlier M4/CE review obligations remain protected.

## Task packet for future implementation

For new or materially revised tasks include: intended outcome; exact owning contracts;
existing facilities to inspect for reuse; allowed specialization; compatibility obligations;
acceptance evidence; scope boundary; and where discoveries must be recorded.
Expected file lists are guidance, not permission to duplicate existing services.
Use the [main discovery workflow](../src/hardware_benchmark/main_design.md#discovery-and-contract-maintenance).

## DOC-CONSOLIDATE-01 and proposed design follow-ups

DOC-CONSOLIDATE-01 / done / 2026-10-23: owner authorized documentation changes and review.
Outcome: shared obligations, execution records, workload outline, resource/report direction,
status corrections and agent routing. [Assessment and review](../docs/alignment/consolidation_2026-10-23.md)
records evidence and limits. No production code, runtime checks or release priority changes.

Owner selected strategy 3 contracts on 2026-10-26. Lifecycle/report candidates are
ready for design review; the suite draft remains conditional. These are not runtime
implementation acceptance; RELEASE-01 and existing review obligations remain protected.

| ID / status | Depends on | Outcome / acceptance | Scope boundary |
| --- | --- | --- | --- |
| DESIGN-LIFECYCLE-01 / review | DOC-CONSOLIDATE-01; owner selection | [Lifecycle candidate](../src/hardware_benchmark/experiments/lifecycle_contract.md): RF/CNN state/event/resource mapping and failure/recovery limits; synthetic scenario walkthrough complete | No supervisor rewrite or new schema producer |
| DESIGN-REPORT-01 / review | DOC-CONSOLIDATE-01; owner selection | [Comparison candidate](../src/hardware_benchmark/reports/comparison_contract.md), metric dictionary and wireframes checked with 15 synthetic scenarios; owner acceptance pending | No renderer implementation or new statistics |
| DESIGN-SUITE-01 / backlog | Accepted lifecycle/report decisions; owner selection | [Conditional session draft](../src/hardware_benchmark/experiments/session_composition_contract.md) prepared; acceptance/activation waits for lifecycle/report decisions | No generic plugin framework, accelerator work or code activation |

## Research-informed next steps — 2026-10-25

Owner requested actionable planning for all six recommendations. This section is part
of the sole execution queue, not a second roadmap. It elaborates existing task IDs and
adds bounded follow-ups; it does not claim implementation, runtime verification, or
completion of manual acceptance. RELEASE-01 remains the protected P0 task; see the control panel for current review status. Planning
authorization does not start code changes, downloads, installation, publication or submission.

Read the selected strategy and its owning contracts rather than this entire section.
Strategies 1–6 give the recommended progression, not an unconditional dependency chain:
research/design work can proceed independently of release reproduction; new implementation
waits for release acceptance or an explicit protected-scope decision. CPU-first workload
work does not depend on GPU success. Existing task statuses above remain authoritative.

### Strategy index and additional queue entries

| Sequence | Task ownership | Next concrete deliverable |
| --- | --- | --- |
| 1. Release and acceptance | RELEASE-01 and existing CE/M4 review tasks | Reproduction evidence plus explicit outstanding/manual acceptance results |
| 2. Research integration | RESEARCH-INTEGRATE-01 | Repository-local evidence index and research-to-contract decision map |
| 3. Lifecycle and reporting | DESIGN-LIFECYCLE-01, DESIGN-REPORT-01, DESIGN-SUITE-01; MEASUREMENT-01 | Accepted contracts followed by one bounded implementation slice |
| 4. Explanatory pilot | EXPLAIN-PILOT-01 | Same-model/same-input comparison of resident and end-to-end prediction |
| 5. Accelerator feasibility | GPU-SPIKE-01 | Verified native route or reproducible, bounded rejection |
| 6. Distinct coverage | COVERAGE-SELECT-01, COVERAGE-IMPL-01 | One justified new workload family, with explicit coverage and limits |

New entries below are backlog, not automatically ready. Dependencies are completion
gates; triggers describe selection/input decisions. Existing task IDs are expanded below
without creating duplicate queue rows or changing their priority.

| ID | Priority | Status | Depends on | Trigger | Outcome |
| --- | --- | --- | --- | --- | --- |
| RESEARCH-INTEGRATE-01 | P1 | done | DOC-CONSOLIDATE-01 | Selected by owner 2026-10-25; six packages located | [Preserved collection and adoption map](../docs/research/README.md); [integration evidence](../diary/sessions/2026-10-25-research-integrate-01.md) |
| MEASUREMENT-01 | P1 | backlog | DESIGN-LIFECYCLE-01; DESIGN-REPORT-01; RELEASE-01 unless protected exception recorded | Review proposed CNN slice and approve bounded format/behavior decisions | [MEASUREMENT-01 packet](../docs/measurement_01_implementation_packet.md); additive provenance/qualified view; no code started |
| EXPLAIN-PILOT-01 | P1 | backlog | MEASUREMENT-01 | Freeze hypothesis, workload, boundaries and resource budget | Repeated paired native evidence with qualified interpretation |
| COVERAGE-SELECT-01 | P1 | backlog | RESEARCH-INTEGRATE-01; EXPLAIN-PILOT-01 | Select next coverage decision | Workload design record and candidate selection evidence |
| COVERAGE-IMPL-01 | P1 | backlog | COVERAGE-SELECT-01; MEASUREMENT-01 | Accept pinned recipe, resource limits and scoped dependency/artifact plan | One CPU-first family with validated evidence and reports |

DESIGN-SUITE-01 is required before implementing mixed-family session behavior, not before
every single-workload pilot. GPU-SPIKE-01 retains its existing trigger and timebox; neither
COVERAGE task requires a successful GPU probe. H1–H5, community aggregation, prediction,
NPU support and distributed suites retain their existing gates.

### 1. Complete release reproduction and visible acceptance

Task: RELEASE-01, with findings routed to the existing CE-ACCEPT-01, CE-DESKTOP-01,
CE-HTML-01 and M4 review owners. Contracts: [charter](competition_rules_and_goals.md),
[README](../README.md), [RF contract](../docs/configurable_rf_experiments_design.md),
[PyTorch CNN contract](../docs/cnn_training_foundation_design.md) and existing review packets.
Reuse the current CLI, packaged launchers, saved plans, readers and report exporters.
This strategy adds execution detail to the existing release gate; it adds no feature gate.

Implementation sequence:

1. Freeze the candidate identity: commit, dirty-diff digest if applicable, package/build
   identities and environment. Inventory what is actually being released. Keep NumPy
   source, optional RF/CNN source, packaged worker and visible GUI claims separate.
2. Create a reproduction matrix: core-only install; optional ML install; packaged launch;
   CPU run; saved-result reopen; comparison; Markdown/HTML export. For each row name its
   command or human action, expected artifact, evidence location and applicable host.
   Do not require an optional dependency to make core-only use succeed.
3. Use a fresh environment or extracted package outside the development environment's
   implicit dependencies. Record whether this is merely a clean environment on the same
   host or an actual clean-machine test. Reproduce the documented bounded commands.
4. Run full automated milestone checks using the selected project Python. Capture exact
   commands/results, not just a total test count. Investigate failures as scoped fixes;
   do not introduce research-driven architecture changes into the release candidate.
5. Exercise visible start, progress, cancel, completion, report reopen and failure states.
   Review keyboard operation, readable status/error text and offline report navigation.
   Record human review separately; an automated worker run cannot close a visible UI gate.
   If a browser tool cannot open local files, leave that review open for a normal browser.
6. Assemble sanitized example reports and reproduction instructions; retain original raw
   artifacts separately. Check provenance, rights and required charter evidence. Prepare
   the Swedish narrative/assets using existing rules, without submitting or publishing.

Acceptance: a release matrix with passed/failed/not-tested rows and linked evidence;
reproducible CPU run/read/export/comparison; full checks passing for the candidate;
required review outcomes recorded or explicitly left open. State OS, host architecture,
process architecture and dependency support limits. AMD64 execution on ARM64 hardware
does not establish native ARM performance. Missing hardware remains untested.

Stop: update release/review statuses only to the extent supported by evidence. Retain
the frozen candidate and backups. Submission remains SUBMIT-01 with its own authorization.
Discoveries belong in the affected task/contract, not in a rewritten human diary.

### 2. Integrate research as evidence and decisions

Task: RESEARCH-INTEGRATE-01. Owners: [documentation map](../docs/documentation_map.md),
[main design](../src/hardware_benchmark/main_design.md) and the relevant area contracts.
Existing sources are the six research packages in the chat workspace's `research/`
directory: resource compendium, bottleneck transitions, dataset properties, quality-preserving
optimizations, cross-platform execution and benchmark coverage. The original strategy required a portable tracked collection; that import is now
completed in [docs/research](../docs/research/README.md). Original locations and hashes
remain in its manifest. The implementation sequence below is retained as the task contract.

Implementation sequence:

1. Inventory package files and provenance: study date, source index, narrative, experiment
   IDs, templates, validators and generated outputs. Preserve stable BT/DP/BC and other
   existing identifiers. Record content hashes and the original package locations.
2. Create `docs/research/README.md` as navigation and an evidence-status explanation;
   import the bounded research packages into `docs/research/` with their internal relative
   links intact. Exclude caches, credentials, downloaded models and private benchmark data.
   Preserve original research wording; put project adoption decisions in a separate file.
3. Create `docs/research/adoption-map.md`: finding/source ID; proposed project implication;
   affected contract; existing implementation evidence; missing evidence; owning task ID;
   decision/revisit condition. This is a decision map, not another status queue.
4. Prioritize the links that affect near-term behavior: quality eligibility; timing
   boundaries; native/process architecture; requested/observed placement; dataset identity;
   trial versus sample; failure coverage; bounded coverage selection.
5. Label claims as published evidence, analytical example, proposed experiment or local
   measurement. Synthetic selection examples do not validate suite minimality. Research
   validation scripts check artifacts, not hardware performance or scientific conclusions.
6. Link the collection from the documentation map and this task. Reconcile accepted
   requirements into their owning area designs, preserving original human research intent.
   Record unresolved differences rather than silently making a paper's setting universal.

Acceptance: all imported local links/anchors resolve; source IDs and experiment references
are preserved; validators run only after inspection confirms their scope and side effects;
every near-term adopted finding has a contract and task owner. Record what remains a
proposal. Count unique sources only after deduplication, not by adding package totals.

Stop: a portable research collection and actionable adoption map. No runtime changes,
external publishing, full literature refresh or model/dataset downloads in this task.

### 3. Resolve lifecycle/report contracts, then implement one slice

Tasks: DESIGN-LIFECYCLE-01, DESIGN-REPORT-01, DESIGN-SUITE-01 and MEASUREMENT-01.
Owners: [experiments](../src/hardware_benchmark/experiments/experiments_design.md),
[reports](../src/hardware_benchmark/reports/reports_design.md),
[datasets](../src/hardware_benchmark/datasets/datasets_design.md),
[benchmarks](../src/hardware_benchmark/benchmarks/benchmark_design.md),
[presentation](../src/hardware_benchmark/presentation/presentation_design.md).
Inspect `experiments/rf_supervisor.py`, `experiments/torch_execution.py`, existing RF/CNN
plans/profile validation, `reports/torch_report.py` and desktop/report adapters before
choosing an abstraction. The code paths, not similar names, establish reuse opportunities.

Design sequence:

1. DESIGN-LIFECYCLE-01: map both current RF and PyTorch CNN flows into state/event tables.
   Include planned/not-started, preparing, running, completed, failed and interrupted
   outcomes; distinguish invalid configuration, unsupported runtime and unavailable target.
   Describe actual emitted evidence and cancellation boundaries rather than asserting that
   the implementation already uses these proposed common states.
2. Assign ownership and cleanup for child process, prepared data, model, temporary files,
   final artifacts and caches. Specify partial-write/reopen behavior, disk-write failure,
   parent/worker exit races, timeout limits and orphan handling. Record unsupported recovery
   guarantees explicitly; restartability is not automatic resume.
3. DESIGN-REPORT-01: define a metric dictionary with units, aggregation population, timed
   boundaries, warm/cold policy and missing-value meaning. Separate attempted trials from
   within-trial samples; expose requested/resolved configuration and raw outcome coverage.
4. Define three views: all execution evidence, quality qualification, and eligible
   performance comparison. Current CNN summaries include finite completed trials even
   when their quality gate fails. Preserve that diagnostic evidence while designing a
   separately labelled qualified view with pass/fail/unknown counts and denominators.
   Do not hide rejected trials or rank a configuration solely on occasional passing runs.
5. Distinguish an absolute task-quality threshold from preservation relative to a baseline.
   Specify the applicable preservation class, evaluation split, tolerance/margin, repetitions
   and selection policy before evaluating candidates. Insufficient evidence stays unknown.
   Time-to-quality requires a separate stopping/evaluation protocol; do not infer it from
   a fixed-epoch duration or silently change the current training recipe.
6. Specify comparison eligibility for changed model/input hashes, preprocessing, work,
   numerical policy, timing boundary, seed population or placement. Present incompatible
   results side by side with reasons; do not manufacture a speedup across different work.
7. DESIGN-SUITE-01: only after those decisions, specify a bounded RF-then-CNN session:
   preview, ordered execution, data reuse/retention, resource release, cancellation and
   reopen. Record why any shared service fits both workloads and why specialization remains.

Required design examples: successful run; partial epochs; missing runtime; unavailable
telemetry; low-quality completion; evidence-write failure; incompatible dataset/seed policy;
and a legacy report lacking new provenance. Walk each through lifecycle, persistence,
comparison and beginner-facing presentation. Label invented fixtures as synthetic.

MEASUREMENT-01 implementation packet:

1. Select RF or PyTorch CNN as the first vertical slice and record why. Freeze the exact
   new fields/behavior and owning contracts before coding. Prefer an additive versioned
   companion record or separately versioned format; do not expand strict legacy schema
   1.0 silently or add arbitrary optional fields to every existing configuration.
2. Implement collection, bounded validation/reader, qualified aggregation and report
   explanation together. Keep CLI/desktop adapters thin. Common metadata includes identity,
   lifecycle, provenance and measurement policy; workload records retain their own metrics.
3. Add focused tests for quality pass/fail/unknown, excluded-result denominators,
   incompatible comparisons, legacy reads, partial evidence and invalid timing/metadata.
   Test meaningful behavior, not duplicated implementation details. No speed thresholds.
4. Run typing/lint/format, focused tests and full checks at the milestone gate; perform one
   tiny native end-to-end run and reopen its artifacts. Record collection overhead with a
   bounded enabled/disabled comparison where instrumentation has changed the timed path.

Acceptance: design examples have consistent meanings; existing formats/CLI remain readable
and usable; raw evidence is retained; qualified summaries disclose populations; no claims
exceed measured placement/quality. Stop after one complete slice. A generalized supervisor,
plugin registry, all-workload migration or UI rewrite requires its own evidenced task.

### 4. Run one explanatory pilot using an existing workload

Task: EXPLAIN-PILOT-01. Owners: experiments, benchmark/report contracts above and
[suite protocols](../src/hardware_benchmark/experiments/suites_design.md). Reuse existing
RF/CNN model preparation, data generation, prediction validation and persistence. Choose
the path with accessible fitted-model reuse; any adapter needed to expose boundaries must
be scoped explicitly rather than treated as already implemented.

Question: how much does resident prediction describe the time of a complete prediction
request on this host? This is a boundary/overhead experiment, not proof of a hardware
bottleneck from a single timing ratio.

Implementation sequence:

1. Freeze one trained model instance/checkpoint, held-out input bytes and order, output
   requirements, dtype, thread policy and batch shape. Training is outside both prediction
   lanes. If saving/loading the artifact is unsupported, use the same in-memory instance
   and label the omitted model-load cost rather than inventing a reload implementation.
2. Define lane R: model and prepared inputs resident; time prediction through completed
   output availability. Define lane E: a declared input boundary through preprocessing,
   prediction and output materialization. Choose and document exactly which input operations
   E includes. Process startup/model load belong in separately named cold-start cases if
   implemented. Do not subtract overlapping stage times to claim an additive decomposition.
3. Predeclare a small plan: one default shape, optionally one second supported batch shape,
   and paired repetitions in counterbalanced R/E order. A starting proposal is five paired
   trials with fixed warmup/sample counts; freeze actual counts and a total runtime/memory/
   disk cap after an untimed feasibility check. These are planning values, not statistical
   guarantees or predictions of runtime. Stop visibly at the cap and retain unstarted cases.
4. Record phase timing, total wall time, completed work, quality/output equivalence, failure
   coverage, host/process/runtime identity and available memory/thermal context. Distinguish
   observed process peak from estimates and device memory. Unsupported telemetry is unknown.
5. Validate identical semantic inputs and outputs under the declared tolerance. Show raw
   pairs and paired differences/ratios, with trial variation and sample population. If the
   study is too small for a reliable interval, state that rather than overclaim significance.
6. Interpret: resident/end-to-end gap; effect of batch change if included; whether fixed
   overhead appears material; alternative explanations and next discriminating experiment.
   A null or inconclusive result is acceptable if the experiment was valid and informative.

Acceptance: replayable plan and artifact identities; two explicit timing boundaries;
quality-qualified paired outcomes; failures/unstarted cases retained; a report that separates
observation from mechanism hypothesis. Automated checks cover boundary selection and record
integrity; native evidence establishes actual timing. No automatic identification of a
memory/compute bottleneck without supporting evidence. Stop after this pilot and record
contract defects separately; do not expand into the full BT atlas or adaptive H1 search.

### 5. Perform a bounded accelerator feasibility investigation

Task: GPU-SPIKE-01, retaining its existing priority and one-to-two-session timebox.
Owner: [backends](../src/hardware_benchmark/backends/backends_design.md), with discovery,
workload and report contracts. Inspect existing discovery and optional CPU dependencies;
the pinned CPU PyTorch route is not evidence of GPU support. Start from actually accessible
hardware, including the reported AMD desktop if available; do not presume CUDA or an NPU.

Implementation sequence:

1. Record physical devices, OS, host/process architecture, driver and interpreter versions.
   Resolve inventory-to-runtime device identity where possible. If the host is inaccessible,
   record the blocker and next access action; do not mark feasibility successfully tested.
2. Check current primary vendor/runtime support documentation for the exact platform and
   workload signature. Pick one credible optional route and record rejection reasons for
   others. Freeze the timebox and dependency/install plan; do not replace the working CPU
   environment or perform driver/firmware/hardware tuning as an incidental step.
3. Use an isolated optional environment and bounded subprocess probe. Test import, runtime
   target visibility, preparation, an operation and then a small supported workload. Record
   support at each stage; enumeration alone is not successful execution.
4. Establish actual placement using runtime-supported evidence. Separate host submission/
   preprocessing from CPU execution of model operators. Unknown/mixed placement remains
   diagnostic evidence and cannot enter a strict accelerator-only comparison.
5. Compare with a CPU reference using the same inputs, logical work and numerical contract.
   Validate outputs, synchronize completion correctly, and separate setup/compile, transfer,
   resident execution and end-to-end timing. Record requested/effective precision, fallback,
   conversion and cache behavior. Keep quality and failure coverage visible.
6. Apply controlled-code rules first. A best-supported-backend lane is optional and requires
   a declared tuning budget plus the same useful-output/quality requirement. It is not a
   pure hardware attribution experiment. Never substitute a smaller model under the same ID.

Acceptance: either reproducible native execution with placement/reference evidence, or a
documented rejection after the bounded investigation. Unsupported signatures, runtime errors
and absent access are distinct outcomes. Record installation/setup burden as an outcome.
Stop at the timebox. Success proposes a separately scoped production adapter packet;
rejection preserves CPU functionality and does not block the next CPU workload. No purchases,
cloud provisioning, generalized backend API or cross-vendor matrix expansion in this spike.

### 6. Add one workload that contributes distinct coverage

Tasks: COVERAGE-SELECT-01 and COVERAGE-IMPL-01. Owners: benchmark workload design record,
datasets, experiments, backends and reports. Use the imported benchmark-coverage catalogue
and adoption map when available. The proposed five-family suite is a candidate, not an
empirically proven minimum; its 17 case groups are not one implementation assignment.

COVERAGE-SELECT-01 sequence:

1. Map existing measured coverage and limitations. NumPy squaring/reduction is not dense
   neural inference; RF is not histogram gradient boosting; CNNs do not establish KV-cache,
   embedding-locality or graph coverage. Mark proposed versus native-verified coverage.
2. Compare a small causal-transformer inference candidate with a narrower embedding/gather
   candidate. Assess incremental mechanism coverage, memory fit, dependency/setup cost,
   artifact/license availability, deterministic validation options, sustained runtime and
   maintenance burden. Record why the winner is worth adding rather than assuming LLM priority.
3. Default transformer scope is CPU-first batch-one inference with separate prefill and
   decode. Pin checkpoint/tokenizer revisions and input token sequences before implementation;
   inspect licenses, artifact size, RAM/disk estimates and offline reuse. No model name alone
   is a reproducible recipe. If it does not fit, select a new explicit recipe instead of
   silently shrinking it. Embedding alternative: fixed table/query identities, uniform and
   skewed accesses with equal lookup counts, and exact/reference output checks.
4. Complete the workload design record: question, fixed/varied axes, work and quality,
   dataset properties, stage boundaries, resource ownership, failure behavior, comparison
   rules and expected coverage. Inspect existing facilities and justify every specialization.

Selection acceptance: a traceable decision, pinned recipe/artifact acquisition plan,
preflight budgets and a bounded implementation packet. No download or benchmark is required
to call the design complete; unresolved size/support inputs must be visibly conditional.

COVERAGE-IMPL-01 sequence:

1. Add the selected optional dependency/data path without changing core-only installation.
   Asset acquisition is explicit, with integrity checks, license/provenance and cache policy;
   preview must not download. Reuse dataset identity, plan validation and saved evidence.
2. Implement a tiny semantic fixture first, then the pinned real recipe. For transformers,
   specify decode semantics: fixed continuation replay for controlled execution, or actual
   generation with declared sampling/stop policy. These measure different work and must not
   share an ambiguous tokens/second label. Record prompt/output counts, tokenizer identity,
   KV-cache policy and actual completion; padded tokens and early stops stay visible.
3. Implement separated prefill/decode stages, bounded warmup/repetitions and explicit total
   work. Distinguish time to first token from prefill-only time when input/setup is included.
   CPU reference checks and task-quality policy must match the claim; finite outputs alone
   do not demonstrate task usefulness. Quantization and alternative models are later lanes.
4. Add cancellation/partial outcomes, unavailable dependency, unsupported signature and
   preflight/runtime OOM handling. Do not report skipped work as zero latency or silently
   modify batch/context/precision. Estimate capacity before starting; do not intentionally
   drive the machine to failure outside a separately selected capacity protocol.
5. Extend bounded readers and existing report paths with workload-specific metrics and
   common provenance/quality explanations. Preserve historical formats and CLI behavior.
   Add focused validation/reader/failure tests, run static checks and the milestone suite,
   then retain one bounded native CPU pilot with exact artifacts and configuration.
6. Update the coverage map with measured evidence, elapsed suite cost and limitations.
   Evaluate whether the family changes a diagnostic decision unavailable from RF/CNN.
   Keep a costly or redundant candidate optional/deferred; do not claim minimality from
   timing correlation alone. Multi-platform redundancy validation remains later work.

Acceptance: one reproducible optional family; explicit work/quality and stage metrics;
validated failures and legacy compatibility; native pilot and documented incremental
coverage. Stop before graph, diffusion, MoE, training, distributed/cloud or NPU extensions.
The next family is selected from remaining evidenced gaps, not merely catalogue order.

### Planning maintenance and verification

For each selected task, use the existing completion protocol and session evidence record.
Update owning contracts when accepted semantics change; keep live status here. Link actual
artifacts and commands, never future test paths as passed evidence. Separate automated,
native and human review. Revisit this sequence after the explanatory pilot and accelerator
spike, using observations rather than automatically executing every backlog entry.

This 2026-10-25 planning addition changes no code, dependencies, runtime formats or research
artifact location. It is documentation authorization only. Documentation verification:
check relative links/anchors, task IDs/dependencies, consistency with protected release
scope, and `git diff --check`; runtime tests are unnecessary for this prose-only change.

### RELEASE-01 strategy execution — 2026-10-25

Status: review. [Session evidence](../diary/sessions/2026-10-25-release-01.md) and
[release packet/checklist](../docs/releases/2026-10-25/README.md) record clean core/ML
installs, 557 passing tests plus static gates, rebuilt portable CPU/RF/CNN acceptance,
a visible default start/cancel/complete walkthrough, and the corrected profile labels.
All 74 final build/source hashes match; base revision plus source repair identifies the
candidate. Owner/browser/full custom-profile review, narrative/rights and usage evidence
remain open. No publication or submission; strategy 2 remains unstarted.

### RESEARCH-INTEGRATE-01 execution — 2026-10-25

Selected by owner; documentation-only milestone complete. Imported six research packages
and the linked proposal (66 files) without changing their bytes. Added provenance manifest,
package-qualified bibliography, research navigation and ten adoption decisions with
contract/task owners. Reaffirmed existing obligations; proposed schema/statistics/backend
changes remain gated. Five inspected builders/validators passed in a separate copy with
byte-identical generated JSON. Import integrity, JSON and local links/anchors checked;
see [session evidence](../diary/sessions/2026-10-25-research-integrate-01.md).

No runtime changes, literature refresh, downloads, new native measurements or screen/input
automation. RELEASE-01 and prior CE/M4 review remain open. Strategy 3 is next proposed,
not started; MEASUREMENT-01 retains its dependencies and release/exception gate.

### Strategy 3 contract execution — 2026-10-26

Owner selected lifecycle/reporting contracts; no remote screen or input access used.
DESIGN-LIFECYCLE-01 and DESIGN-REPORT-01 are review: source-mapped states/persistence,
resource ownership and recovery limits; current metric dictionary; three report views;
all-required-slot qualification; comparison mismatch rules; static beginner-facing
wireframes; 15 synthetic lifecycle/persistence/report scenarios. See the
[session](../diary/sessions/2026-10-26-strategy-03-contracts.md) and
[scenario walkthrough](../docs/lifecycle_reporting_scenarios.md).

Design decisions proposed for acceptance: additive records preserving legacy summaries;
separate diagnostic/quality/comparison views; no configuration speedup from passing-only
subsets; explicit missing provenance; no hard-timeout/orphan-recovery claim without native
evidence. The first [MEASUREMENT-01 packet](../docs/measurement_01_implementation_packet.md)
recommends CPU CNN because its existing quality/trial observations support a bounded slice.

DESIGN-SUITE-01 remains backlog with a conditional RF-then-CNN draft; it is not accepted
ahead of its dependencies. MEASUREMENT-01 remains backlog, with release acceptance or a
recorded protected exception still required. No such exception is recorded by this work.
Strategy 4 EXPLAIN-PILOT-01 is not ready until the measurement slice is implemented.
No runtime edits, schema migration, benchmarks, downloads or UI review were performed.
