# Research-to-project adoption map

Recorded 2026-10-25 against source revision `private-revision-078`.
Source inspection and prior dated evidence are distinguished below; no new runtime test
was run. [Research index](README.md) defines evidence classes and source namespaces.
The [task tree](../../agent-design-and-project-goals-documentations/task_tree.md) owns
live task status. RI identifiers identify decisions in this document, not new tasks.

## Decision rules

**Reaffirmed** means an existing contract already owns the requirement; research adds
rationale, not new behavior. **Proposed** means a concrete follow-up for the named task,
requiring its normal selection/design gates. **Deferred** retains useful evidence for a
later capability. None of these labels means an experiment was executed or an API changed.

Research source IDs below are qualified by their linked package. A protocol's source
references are preserved in its ledger/index; source-reported effects retain their
original workload, implementation and inspection limits. No universal speedup is adopted.

## RI-01 — Quality eligibility and diagnostic evidence

- Evidence: [quality protocols](quality-preserving-optimizations-2026-10-24/experiments.md),
  QX-01 and QX-16; [preservation tables](quality-preserving-optimizations-2026-10-24/evidence-tables.md),
  QO-01–QO-24; [cross-platform tracks](cross-platform-execution-2026-10-24/testing-tracks.md), common admission.
- Finding/implication: a completed fast run is not automatically a useful performance
  improvement. Keep execution validity, task quality and comparison eligibility separate.
- Contract owner: [reports](../../src/hardware_benchmark/reports/reports_design.md#common-report-contract)
  and the [CNN recipe](../cnn_training_foundation_design.md). Tasks: DESIGN-REPORT-01, then MEASUREMENT-01.
- Existing evidence: [CNN summarizer](../../src/hardware_benchmark/reports/torch_report.py)
  validates `quality_pass` from raw loss/accuracy but selects aggregate populations by
  `status == "ok"`, not quality. This deliberately retains finite low-quality trials.
- Missing evidence/deliverable: design three views—every attempt, quality qualification,
  eligible comparison—with trial IDs and pass/fail/unknown denominators. Add illustrative
  all-fail, mixed, unknown and complete-pass fixtures before implementation. Define whether
  a configuration with mixed qualification can support a comparison; do not cherry-pick
  passing seeds or silently change existing summary semantics.
- Decision: retention is reaffirmed; the separate eligible view is proposed. Revisit when
  DESIGN-REPORT-01 selects population and compatibility rules. Fixed synthetic accuracy
  >=0.75 is an absolute recipe gate, not baseline-relative quality preservation.

## RI-02 — Explicit timing boundaries and lifecycle cost

- Evidence: [BT atlas](bottleneck-transitions-2026-10-23/transition-atlas.md), BT-01,
  BT-17, BT-22 and BT-23; [cross-platform protocols](cross-platform-execution-2026-10-24/testing-tracks.md), CX-04/CX-07.
- Implication: distinguish resident execution, request/application latency, setup and
  amortization. Overlapping phases cannot be summed into end-to-end wall time.
- Owners: [experiments](../../src/hardware_benchmark/experiments/experiments_design.md),
  [reports](../../src/hardware_benchmark/reports/reports_design.md). Tasks: DESIGN-LIFECYCLE-01,
  DESIGN-REPORT-01, MEASUREMENT-01; subsequent native evaluation EXPLAIN-PILOT-01.
- Existing evidence: the CNN contract separates epoch brackets, stage wall time, warmup,
  preparation and evaluation; the summarizer uses summed epoch durations and per-trial
  prediction medians. These are not interchangeable total elapsed measurements.
- Missing deliverable: a dictionary stating unit, clock, start/end operations, completion
  method, warmup/cache state, included validation/checkpoint work and aggregation population
  for each emitted metric. Paired resident/end-to-end measurements must use the same model,
  inputs and useful-output checks. Report setup costs even if no break-even is reached.
- Decision: boundaries reaffirmed; a common dictionary and paired measurement slice are
  proposed. Revisit when the chosen boundary can be mapped to actual code and saved fields.

## RI-03 — Host, process and runtime architecture

- Evidence: [cross-platform protocols](cross-platform-execution-2026-10-24/testing-tracks.md),
  CX-09, sources S26/S27 in that package's ledger.
- Implication: physical ARM64 hardware and AMD64 process execution describe different
  parts of one configuration. Do not label the latter native ARM performance.
- Owner: [backends](../../src/hardware_benchmark/backends/backends_design.md), with
  [discovery](../../src/hardware_benchmark/discovery/discovery_design.md). Tasks: MEASUREMENT-01 and GPU-SPIKE-01.
- Existing evidence: [release session](../../diary/sessions/2026-10-25-release-01.md)
  explicitly records Windows ARM64 host/AMD64 Python. The
  [CNN context writer](../../src/hardware_benchmark/experiments/torch_execution.py)
  uses `platform.machine()` for `host_architecture` and records compiler/OS strings.
  That field alone is not independent proof of physical ISA versus process ABI or translation.
- Missing deliverable: provenance fields and probe method for OS architecture, process ABI,
  runtime build, translation/emulation and unknown detection. Verify fixture distinctions
  before any new native/translated comparison; a same-host paired run remains future work.
- Decision: truthful architecture separation reaffirmed; richer observation is proposed.
  Revisit with a selected schema-compatible measurement slice; do not rewrite old evidence.

## RI-04 — Requested versus observed placement

- Evidence: [cross-platform protocols](cross-platform-execution-2026-10-24/testing-tracks.md),
  CX-01/CX-08, sources S05/S08/S09/S10/S12/S34; [capability matrix](cross-platform-execution-2026-10-24/capability-matrix.md).
- Implication: a discovered accelerator or selected provider is not verified execution.
  Host orchestration is distinct from CPU execution of model operators.
- Owner: [backend placement contract](../../src/hardware_benchmark/backends/backends_design.md#placement-and-fallback).
  Task: GPU-SPIKE-01; report representation belongs to DESIGN-REPORT-01.
- Existing evidence: CPU NumPy/sklearn/PyTorch paths exist. The backend contract explicitly
  says no general accelerator probe/adapter exists; the release establishes CPU execution only.
- Missing deliverable: one bounded probe recording enumeration, signature support,
  preparation, reference correctness, synchronization and actual placement evidence.
  Preserve unsupported, unavailable, mixed and unknown outcomes with reasons. Unknown
  placement cannot qualify for a strict target-only comparison.
- Decision: strict/mixed separation reaffirmed; the 16 documented routes remain deferred
  candidates. Revisit current official support documentation for the exact host before a
  selected spike; this dated matrix is not an install plan or support guarantee.

## RI-05 — Dataset identity and properties beyond size

- Evidence: [dataset taxonomy](dataset-properties-2026-10-24/property-taxonomy.json),
  DP-01–DP-11; [matched protocols](dataset-properties-2026-10-24/experiments.md),
  especially PX-01/PX-04/PX-08/PX-15/PX-18.
- Implication: record count or bytes cannot stand in for logical data, physical
  representation, access schedule or work. Reordering the same values may change locality.
- Owners: [dataset retention contract](../../src/hardware_benchmark/datasets/datasets_design.md#reuse-and-retention-contract),
  [suite protocols](../../src/hardware_benchmark/experiments/suites_design.md).
  Tasks: DESIGN-SUITE-01, MEASUREMENT-01 and EXPLAIN-PILOT-01.
- Existing evidence: [CNN generation/digests](../../src/hardware_benchmark/datasets/torch_cnn.py),
  saved array hashes in torch_execution, and the [RF contract](../configurable_rf_experiments_design.md)
  already establish bounded recipe/data identity. Neither implements the whole DP taxonomy.
- Missing deliverable: select relevant descriptors at the stage consumed by the workload,
  with units, measurement method and unknown values. Separate generation/hash/load/convert
  time and prove identical arrays for the first paired pilot. Reject mismatched digests.
  Keep logical versus encoded size separate; no new schema demands all 60 taxonomy metrics.
- Decision: identity/controlled transformations reaffirmed; property enrichment proposed
  only where explanatory. Revisit when a selected intervention names its matched invariants.

## RI-06 — Trials, samples and statistical population

- Evidence: [quality protocol rules](quality-preserving-optimizations-2026-10-24/experiments.md),
  common execution rules; [cross-platform statistics](cross-platform-execution-2026-10-24/testing-tracks.md).
- Owners: [experiment composition](../../src/hardware_benchmark/experiments/experiments_design.md#composition-and-resource-policy),
  reports. Tasks: DESIGN-REPORT-01 and MEASUREMENT-01.
- Existing evidence: [aggregation test](../../tests/unit/test_torch_cnn.py),
  `test_aggregation_counts_trials_not_prediction_samples`, and torch_report retain
  independent trial IDs/counts and summarize five prediction samples within each trial.
  The fixed training pool is shared; this is not independent dataset replication.
- Missing deliverable: name the independent unit, pairing and seed population for every
  statistic. Keep uncertainty unknown when data do not justify it. Specify trial-median
  aggregation versus pooling, paired comparisons and run order before new statistics.
- Decision: no pseudo-replication reaffirmed. Confidence intervals, time-to-quality and
  statistical noninferiority are proposed protocols, not inferred from existing six-trial
  acceptance runs. Revisit when the intended scientific claim and sampling unit are fixed.

## RI-07 — Failure coverage and resource budgets

- Evidence: [cross-platform CX-13](cross-platform-execution-2026-10-24/testing-tracks.md),
  sources S04/S05/S31/S32; [coverage selection](benchmark-coverage-2026-10-24/selection-method.md).
- Owners: [minimum execution record](../../src/hardware_benchmark/experiments/experiments_design.md#minimum-execution-record),
  reports. Tasks: DESIGN-LIFECYCLE-01, DESIGN-REPORT-01, MEASUREMENT-01.
- Existing evidence: torch_report exposes eight outcome categories; RF/CNN worker paths
  retain partial evidence. [Release evidence](../../diary/sessions/2026-10-25-release-01.md)
  includes a cancelled GUI outcome. This does not establish every crash/recovery race.
- Missing deliverable: map actual RF/CNN states to a common scenario table: never started,
  unsupported/unavailable, invalid output, OOM/runtime error, cancellation, forced stop,
  timeout, corrupt/partial evidence and write failure. State cleanup ownership and which
  limits are hard enforcement, estimates or unverified. Preserve total planned denominators.
- Decision: explicit failures reaffirmed; common state mapping proposed. Failed runs are
  not zero-throughput observations; excluded cells remain visible. Revisit with native
  evidence for any new termination/recovery guarantee, not source inspection alone.

## RI-08 — Bounded and nonredundant workload coverage

- Evidence: [BC-00–BC-05 and CC-01–CC-17](benchmark-coverage-2026-10-24/core-suite.md),
  [coverage map](benchmark-coverage-2026-10-24/coverage-map.md), and
  [selection method](benchmark-coverage-2026-10-24/selection-method.md), sources S01–S03 in that package.
- Owners: [workload design record](../../src/hardware_benchmark/benchmarks/benchmark_design.md#workload-design-record),
  suite protocols. Tasks: COVERAGE-SELECT-01, then COVERAGE-IMPL-01; selection also requires EXPLAIN-PILOT-01.
- Existing evidence: CPU numerical, RF and tiny synthetic CNN workflows cover useful
  execution/reporting paths. They do not empirically cover all named BT/DP mechanisms.
  sklearn RandomForest is not the proposed histogram-tree training case CC-16, and the
  16x16 synthetic CNN is not a complete real-image input-pipeline benchmark CC-10.
- Missing deliverable: compare a small candidate shortlist using unique mechanism,
  falsifiable contrast, quality checks, setup/runtime cost, data/license constraints and
  existing infrastructure reuse. Choose one CPU-first family and a bounded recipe.
  Mark coverage as candidate, exercised, exposed or intervention-supported with evidence.
- Decision: bounded selection reaffirmed; full suite deferred. The synthetic set-cover
  solution proves only its invented model. Correlation alone or fewer model names cannot
  justify deleting a case. Revisit after measured costs, failure signatures and held-out
  platform/input checks; proposed 10%/25% tolerances are not adopted universal thresholds.

## RI-09 — Optimization overhead and interactions

- Evidence: QX-02/QX-16 in the [quality protocols](quality-preserving-optimizations-2026-10-24/experiments.md),
  BT-23/BT-32 in the transition atlas.
- Owners/tasks: experiments and reports; DESIGN-REPORT-01 and a later selected optimization
  experiment under EXPLAIN-PILOT-01 only if its scope is explicitly expanded.
- Existing evidence: current workflows have fixed CPU recipes; no search for a best backend
  or quality-preserving optimization winner is established.
- Proposed deliverable: baseline/A/B/A+B, correctness first, held-out quality, setup and
  sustained costs with declared deployment horizon. Record rejected candidates and tuning
  budget. Do not multiply isolated speedups or hide amortization outside the comparison.
- Decision: deferred beyond the first paired-boundary pilot. Revisit when one demonstrated
  bottleneck and a supported candidate justify an optimization experiment.

## RI-10 — Two platform comparison tracks

- Evidence: [Track A and B contracts](cross-platform-execution-2026-10-24/testing-tracks.md),
  CX-02 and CX-16; [structured tracks](cross-platform-execution-2026-10-24/track-contracts.json).
- Owners/tasks: backends, reports and suite protocols; GPU-SPIKE-01 and DESIGN-SUITE-01.
- Existing evidence: no hardware-by-software factorial experiment or multi-platform suite
  has been performed. Historical release reproduction is not a causal attribution study.
- Proposed deliverable: Track A freezes logical work, numerical policy and boundaries;
  Track B records best-found configuration under a declared quality/tuning budget. Separate
  B0 same-artifact from B1 transformed-artifact results and expose supported intersections.
- Decision: proposed for future comparisons, not a runtime feature. Start a selected spike
  with controlled code. Revisit only with supported comparable routes; never report a
  universal percentage of performance attributable to hardware versus software.

## Reconciliation and next design handoff

The source-local owners link back to this map. Existing obligations are reaffirmed there;
new field layouts, lifecycle states, statistics and comparison eligibility remain design
inputs rather than an accidental schema migration. Research templates use their own
version labels and cannot be read as replacements for CPU workload/schema 1.0.

The next selected strategy should produce DESIGN-LIFECYCLE-01 and DESIGN-REPORT-01
decisions: actual RF/CNN state maps, resource ownership, metric dictionary, qualification
views, incompatible-comparison examples and explicit recovery limits. DESIGN-SUITE-01
follows accepted decisions if mixed-family execution is wanted. MEASUREMENT-01 implements
one bounded slice only after its dependencies and release gate (or recorded protected
exception) are satisfied. The unresolved release UI/browser review is not closed by this
documentation milestone and requires no remote screen access to continue design work.
