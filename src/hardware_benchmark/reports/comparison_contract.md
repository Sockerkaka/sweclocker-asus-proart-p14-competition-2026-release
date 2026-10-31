# Measurement meaning, qualification and comparison

DESIGN-REPORT-01, 2026-10-26. **Design candidate for review; not implemented.**
Owner: [report design](reports_design.md). Complements the
[lifecycle contract](../experiments/lifecycle_contract.md) and
[presentation wireframes](../presentation/report_wireframes.md).
Audit base: `private-revision-017`.

## Session report boundary — 2026-10-30

The owner directs the MVP to produce one report with separate suite-owned sections, including
honest failed, aborted and unstarted outcomes and reasons where known. Factual session status
and coverage are allowed; cross-suite analytical summaries, combined graphs, automated winners
and bottleneck conclusions are deferred. Follow the [session report boundary](../experiments/session_composition_contract.md#reports-and-implementation-boundaries).
This direction does not approve every comparison rule in this candidate or alter existing reports.

## 1. Existing behavior and compatibility boundary

[RF summary](rf_experiment_summary.py) validates rows, dataset identities and comparison
groups before aggregating successful compatible trials. Quality is descriptive; an
accuracy warning does not exclude an otherwise valid trial. It uses the per-trial
training duration and per-trial median of five prediction calls.

[CNN summary](torch_report.py) validates fixed work and the stored quality boolean,
then aggregates every status-ok trial per training size, including quality failures.
It retains trial IDs. Session context/datasets are optional reads; unlike RF, it does
not establish equivalent comprehensive cross-run compatibility or dataset-digest
verification from a merged set. A displayed group is not proof of eligibility for a
new comparison. Raw summaries retain their current meaning and format identifiers.

Add a separately versioned companion view for new qualification/comparison rules.
No existing JSON gains unknown fields, no old aggregate silently changes its population,
and no legacy CLI changes behavior. Core-only reopening must remain possible without
sklearn/torch. Raw and derived files are distinguishable and linked by validated identities.

## 2. Metric dictionary

All times below are **seconds**, measured by a monotonic host clock: RF perf_counter;
CNN perf_counter_ns converted to seconds. CPU call completion is the current boundary;
these definitions do not authorize reuse of host timers for asynchronous accelerators.
Counters are exact observed work only within their stated protocol; estimates are labelled.

| Metric / source field | Timed boundary and exclusions | Population / current warm policy |
| --- | --- | --- |
| RF shared generation: datasets.generation_seconds | Generates train/evaluation pools; excludes subsequent overlap checks, describe/digests, read-only flags and persistence | One session observation, never copied into each trial or multiplied by trials |
| RF training-copy preparation: stages.preparation | Copies the training prefix x/y; excludes subsequent describe/hash checks | One trial observation; shared pool already exists |
| RF initialization: stages.initialization | Estimator constructor; excludes get_params validation | One fresh estimator per trial |
| RF training: stages.training | model.fit only; excludes subsequent structure/identity checks, checkpoints and evaluation | One duration per fresh fit; no training warmup; not guaranteed cold library/OS state |
| RF prediction: stages.prediction.samples_seconds | Each of five predict_proba calls; output validation/checkpoint outside brackets | One untimed same-model warmup; five samples within one trained model |
| RF prediction aggregate: prediction_trial_medians_seconds | Median of each trial's five calls, then statistics across trials | Independent execution repeats with fixed model/data seeds, not five independent fits |
| RF evaluation: stages.evaluation | metrics construction (accuracy, confusion and majority baseline); excludes output fingerprint and later identity checks | One duration per trial; quality computation outside prediction timing |
| CNN import: context.runtime_import_seconds | Runtime import/configuration plus metadata, as bracketed in execute; not total worker startup | One worker observation; failed import currently may have no duration |
| CNN preparation: datasets.preparation_seconds | Generate master/held arrays, save .npy and compute array hashes; stops before writing datasets.json | One session observation; no inference-only interpretation |
| CNN tensor_copy_seconds | Copy train/held NumPy arrays and construct CPU tensors | Per trial; excludes dataset generation and model execution |
| CNN warmup_seconds | Disposable model/optimizer construction and one forward/backward/update | Per trial; discarded state; warms runtime, not a measured training step |
| CNN initialization_seconds | Fresh model/optimizer plus initial parameter hashes | Per trial after warmup; different scope from RF constructor timing |
| CNN initial_quality_seconds | Initial training and held-out evaluations | Per trial, outside training brackets |
| CNN epochs[i].seconds | Permutation, batch gather, zero_grad, forward/loss/backward/update and cancel polling | 100 completed epochs; finite checks/checkpoints excluded; partial cancelled epoch labelled partial |
| CNN training_seconds | Sum of completed-trial epoch-loop durations | One scalar per valid completed trial; not fixed work across 128 vs 256 images |
| CNN stage_seconds.training_wall_seconds | Entire training loop including epoch checkpoint writes and finite checks; excludes initial checkpoint and final quality | Per complete training loop; absent on early cancellation is unknown, never zero |
| CNN final_quality_seconds | Final training and held-out evaluation | Per completed evaluation; on cancellation before final checkpoint it may not be durably present |
| CNN prediction_seconds | Five forward calls over 128 held-out images; excludes finite-output checks and final parameter hashing | One untimed prediction warmup; same fitted model, inference mode |
| CNN prediction_trial_median_seconds | Median of five calls per trial, then stats across trials | Trial seeds vary initialization/order; shared data is not independent dataset replication |

The dictionary describes the audited fields, not a guarantee that all partial records
contain them. [Source workload definitions](../benchmarks/benchmark_design.md) and the
family recipes remain authoritative. Warmup differences mean RF/CNN times are not one score.

| Non-time value | Unit / meaning | Missing and comparison rule |
| --- | --- | --- |
| accuracy, baseline_accuracy | Fraction in [0,1]; displayed percent is fraction x100 | Missing quality remains unknown; compare on declared evaluation identity |
| accuracy_delta | Fraction difference; percentage points is x100, not relative percent | Majority baseline comparison is not model-to-model noninferiority |
| CNN loss | Cross-entropy scalar with fixed reduction/recipe | Nonfinite or negative required loss invalidates evidence |
| completed_steps | Optimizer updates, 400/800 for full 128/256 CNN trial | Incomplete work cannot use full-work timing aggregate |
| prediction samples | Calls within one fitted model, exactly five for completed current recipes | No p95/p99, confidence interval or independent-trial inflation from five calls |
| trial n, planned n | Distinct attempt IDs and resolved slots | n=0 -> mean/median/min/max null; n<2 -> sample SD null |
| peak RSS, energy, power, utilization | Require instrument, units, scope, sampling and uncertainty | Not currently produced as qualified metrics; null with unavailable/not_collected reason |
| model/input identity | Recipe, seed policy and observed content hashes with derivation | Same path, name or seed is insufficient; unknown identity restricts comparisons |

**Proposed metric descriptor:** stable metric ID/version, unit, value or null+reason,
workload/timing-policy version, stage, start/end/completion rule, included/excluded work,
clock, warm/cache policy, source paths, aggregation function, exact contributing attempt
IDs, planned population and exclusion reasons. A derived descriptor does not fabricate
timestamps or instrumentation absent from the source record.

No global elapsed time is inferred by summing stages. A new end-to-end boundary must be
timed directly and specify whether load, conversion, output checks and persistence are
included. Throughput must name useful item count, concurrency and denominator. There
is no automatic conversion from fit duration to tokens/s, FLOPs/s or time-to-quality.

## 3. Three report views and exact denominators

### View A: all execution evidence

Show every planned slot, original outcome, evidence validity, completed/partial work,
stage, reason, available diagnostics and raw links. Preserve low-quality finite timing
and interrupted checkpoints. Diagnostic aggregates may reproduce the legacy completed
population only when clearly labelled **all valid completed trials; quality not filtered**.
An invalid source row is visible but contributes no trusted numeric values.

### View B: quality qualification

For a declared gate, partition **all planned slots** into pass/fail/unknown:
`N_pass + N_fail + N_unknown = N_planned`. Unstarted, invalid, incomplete or missing-evidence
slots are unknown for a completed-trial gate. A known quality failure is separate from
execution failure. Also show N_completed, N_valid_evidence and N_not_run; these are
separate dimensions, not extra members to add to the quality partition.

For the current CNN absolute gate: completed required work and valid observations;
final training loss strictly below initial training loss; held-out accuracy >=0.75.
This is a fixed synthetic-task gate. It is not proof of natural-image quality, equal
model capability or relative preservation against another backend/model.

RF currently records quality and a warning for accuracy_delta <=0. Do not convert its
warning into a newly enforced threshold. RF qualification is unknown under a new gate
until that gate is selected/versioned; legacy descriptive statistics remain available.

### View C: eligible comparison

An attempt is eligible for a named metric only if all required predicates are established:
valid source evidence; completed declared work; timing valid for that metric; applicable
quality gate pass; required provenance/placement known; and membership in the declared
comparison contract. Store all exclusion reasons (not just the first).

Show `N_eligible / N_planned` and exact contributor IDs. A pass-only diagnostic population
can be inspected, but **configuration-level comparison is qualified only if every
predeclared required slot for that configuration is eligible**. A known quality failure
makes that configuration disqualified; missing/incomplete information makes it incomplete
or unknown. Do not rank a configuration using a fortunate subset of passing seeds.
This conservative rule is a candidate decision, not a claim about current behavior.
Any future probabilistic success-rate policy must be preregistered and separately versioned.
Apply configuration qualification per resolved case (including training size), not across
different amounts of work. Session totals can sum coverage counts, but do not pool case
timings. Required slots are fixed by that case's resolved repetition plan.

Cross-configuration performance ratios additionally require comparable policies/work.
No ratio is emitted when eligibility, pairing or denominator timing is unknown, or the
denominator is zero. Zero time is not substituted for failed work. No universal winner,
significance claim or confidence interval is inferred from these descriptive statistics.

## 4. Comparison contract and mismatch matrix

The comparison request names its purpose, metric, varied axes, held-fixed axes, pairing,
required gate and population **before** inspecting outcomes. Policies are:

- **matched-work performance:** same semantic work, data/splits, numerical contract,
  quality policy and timing boundary; explicitly varied participant/runtime is allowed.
- **scaling:** declared size axis varies; report per-case time/work/quality, not a same-work
  speedup or efficiency claim. Nested training prefixes remain dependent data.
- **same-task alternative pipeline:** different artifacts/work only under a separate
  task/quality contract; not enabled by a same-work policy.

| Difference | Rule for matched-work comparison | Allowed alternative |
| --- | --- | --- |
| Recipe/architecture or trained-model hash | Must match for same-model inference; training instead matches initialization/recipe/seed policy and reports resulting model hashes | Explicit learning or alternative-pipeline study |
| Input/label/split hash, preprocessing, shape or mask | Must match; reject mismatch even if names/seeds agree | Declared scaling/property intervention with changed-work disclosure |
| Work counts, update count or output requirements | Must match | Fixed-time/time-to-quality requires its own protocol |
| Storage/multiply/accumulator precision or tolerance | Same declared numerical policy required; matching dtype label alone insufficient | Quality-qualified transformed-artifact lane |
| Resident vs request/end-to-end timing | Incompatible metric boundaries | Side-by-side labelled stages; paired-boundary pilot, no hardware speedup |
| Warmup/cache or compilation policy | Match or explicit stratification; unknown actual OS cache is disclosed equally | Separate new-process startup/warm lanes; no fabricated cold-cache claim |
| Seed population/pairing/order | Match declared seed schedule; no pairing from similar labels | Unpaired descriptive results with no paired uncertainty claim |
| Requested versus actual target | Actual placement must meet the chosen policy; unknown strict placement is ineligible | Explicit hybrid/unknown diagnostic lane |
| Hardware/runtime/source revision | May differ only as declared intervention; complete manifests/diffs retained | Unsupported or unobserved differences split comparisons |
| Thread/resource controls | Compare same declared policy with observed effective settings or record confounding | Different resource budgets require a resource-tradeoff view |
| Missing required provenance in legacy report | Unknown compatibility, not equivalent by default | Preserve and display legacy result with explanation |

Model initialization seed equality across frameworks does not prove identical weights.
For training matched-work claims, state whether initialization identity or a matched
distribution is required. Strict reference correctness tests and empirical task quality
answer different questions. Compare across hosts only after the selected policy establishes
placement and supported semantics; do not interpret hardware labels as causal isolation.

### Preservation and time-to-quality

A baseline-relative preservation study must predeclare class (bitwise, numerical,
distributional, empirical noninferiority or time-to-quality), baseline artifact, split,
metric direction, absolute/relative margin and units, pairing, repetitions, interval
method, multiplicity and candidate-selection policy. Calibration/development data must
not substitute for the final audit set. A gate with insufficient data stays unknown.
This task does not choose a universal noninferiority margin or claim statistical power.

Time-to-quality requires a separate evaluation cadence, stopping rule and budget.
If the target is not reached, retain budget-censored outcome and time/work consumed;
do not report zero or the budget as a successful time-to-quality. Existing 100-epoch
CNN duration measures fixed work, not the earliest time the target was reached.

## 5. Validation, unknowns and exports

Validate finite nonnegative timings, finite required quality, positive denominators,
unique attempt IDs, plan alignment and exact counts before aggregation. Zero is allowed
as a recorded finite duration where legacy semantics allow it, but cannot support a ratio.
Never quietly drop NaN/Inf, invalid references or bad hashes to make a summary succeed.

Optional telemetry uses explicit states: observed, not_collected, unavailable or invalid.
Each has a value/null, unit, method and reason. Missing telemetry blocks an energy or
memory claim, not an otherwise valid latency claim. Host/process/native/emulated provenance
is distinct; platform.machine() alone does not independently identify all three.

HTML, Markdown and JSON consume the same validated view and population policy. HTML
filters affect inspection only; planned coverage totals and exclusion explanations stay
visible. Readers must refuse unknown companion versions rather than reinterpret them.
No source record is mutated to improve eligibility. Re-export is deterministic for the
same valid source snapshot/policy; export timestamps are separate from measurement times.

## 6. Review evidence and implementation handoff

[Scenario walkthrough](../../../docs/lifecycle_reporting_scenarios.md) supplies required
success, partial, low-quality, missing-runtime/telemetry, write-failure, incompatible and
legacy examples. [Machine-readable examples](../../../docs/examples/lifecycle-reporting-scenarios.json)
are synthetic design fixtures, not workload outputs or production-schema certification.

Review decisions are the three views, all-required-slot qualification, strict unknown
handling and additive compatibility. The [measurement packet](../../../docs/measurement_01_implementation_packet.md)
selects PyTorch CNN first because its quality observations and trial IDs already exist,
while qualification and provenance need explicit validation. Implementation, native runs
and browser review are separate gates; no new renderer or aggregation code ships here.
