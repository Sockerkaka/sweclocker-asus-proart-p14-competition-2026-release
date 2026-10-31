# Experiment planning and measurement design

Parent: [main design](../main_design.md). Implemented: bounded CPU, RF, NumPy CNN
and PyTorch CPU CNN experiments; newer RF/CNN paths have saved-plan child supervision.
Recorded source/package worker evidence is distinct from pending visible GUI/browser
review. General mixed-workload composition, automated hard deadlines, shared resource
management and resume remain unimplemented. New contracts below are accepted direction,
not retroactive claims about existing formats.

## Execution ownership

The [task tree](../../../agent-design-and-project-goals-documentations/task_tree.md) is the single active queue. Milestones below describe
capabilities, not automatically authorized tasks. Read only the selected task's contracts;
retain blocked/deferred distinctions and record native evidence separately from simulation.

## Competition minimum versus full experiment engine

The [charter](../../../agent-design-and-project-goals-documentations/competition_rules_and_goals.md) controls delivery priorities.
M2/P0 needs one bounded second-workload OR input-size experiment with an explicit question,
case identity, raw samples, errors, and reproducible comparison. A small sequential
configuration list and existing immutable per-run JSON can satisfy that slice. The full
plan language, new session schema, automatic resume, and cross-platform supervisor below
are later engineering goals, not mandatory M2 work. State exactly which guarantees ship.

Keep allocations/repetitions/case counts bounded. Without a supervisor, state that the
in-process runner has no enforceable hard timeout for a hung native call. Accelerator
feasibility can use a separately launched bounded probe; production long-running suites
still require the worker safeguards below. Do not trade honest limits for claimed support.

Associate experiments with the charter's diary/evidence records: question, revision,
configuration, result IDs, failures, and interpretation. Save original completed outputs
and backup important evidence. AI-assisted development usage and benchmarked inference
usage belong to the separate usage ledger; elapsed time and tokens/second are not token
totals. Record known actual counters and accounting boundaries when inference is added.

## Terminology and profile direction — 2026-10-28

Use the [canonical vocabulary](../main_design.md#experiment-vocabulary-and-ownership-contract)
and [illustrated guide](../../../docs/benchmark_vocabulary.md). A suite declares a question
and comparison; a resolved plan records cases, dependencies and order. A task is scheduled
work; a workload describes operations; a worker executes a task; a supervisor coordinates
workers and session-owned dataset lifecycle. Do not rename existing formats or APIs.

A future declarative benchmark profile selects registered workloads/dataset recipes, order,
settings defaults and editable/locked constraints, measurement and execution policies.
A preset stores allowed choices for a matching profile; resolution freezes exact inputs and
limits. A shared baseline can be supplemented by validated workload/case-specific metrics,
timing boundaries or telemetry overrides; record the resolved policy and compatibility.
GUI and headless use should consume the same validated plan. Previewing a profile must
not execute arbitrary extensions or launch work. Extension code, a general language,
and mixed-workload composition remain future work, not capabilities of existing profiles.

## Responsibility

Own plan validation/expansion, target resolution, preflight, ordered case execution,
measurement policy, attempt lifecycle, cancellation, and progress. Use workloads from
benchmarks, inputs from datasets, execution from backends, and persistence from reports.
Neither CLI nor a UI should implement a second experiment loop.

## W1 is the first concrete experiment

Use the [W1 comparison contract](../benchmarks/benchmark_design.md#w1-comparison-contract)
for the fixed preset, identities, CLI, failure variants and placement interpretation.
That contract precedes the general future plan model below. It intentionally uses a small
manifest with existing report files, not the full session schema. Fixed serial ordering
is appropriate for this first diagnostic preset; counterbalancing remains later work.

## Plan contract and bounded coverage

A proposed versioned plan contains workload variants, input/model references, target
selectors, measurement policy, ordering seed, and limits. Resolve it into explicit cases
and persist both requested and resolved plans. Assign a canonical case key from the
workload/version, artifact/input identity, target/runtime settings, and policy. Give each
execution a separate attempt ID; the case key is not an overwrite key or proof of
comparability across machines. Record canonicalization version and full configuration.

Support explicit device selectors, device-type selections, and an intentional all-visible
target mode. Expand all-target mode to each selected runtime target, including both an
integrated and discrete GPU when accessible. Do not suppress CPU because a GPU is faster.
Record physical-device aliases where known so multiple runtimes are not counted as
multiple chips. Use curated scenario lists first; arbitrary Cartesian products are opt-in.

Before execution show case count, targets, unsupported combinations, input/device memory
estimates, sample limits, disk budget, and maximum duration policy. Runtime estimates may
be unknown. Bound cases, warmup, measured work, per-case time, total session time, and
output size. Preview must not benchmark, compile a large model, or download assets.
Runtime probing may be necessary and must be bounded and disclosed.

Example target plan, not current CLI syntax: two matrix shapes on CPU and each visible
GPU; one pinned inference model at batch sizes 1 and 4 on CPU/GPU/NPU. Each unsupported
combination stays visible with its reason. Large/stress presets require explicit selection.

## Proposed case outcomes

| Outcome | Meaning |
| --- | --- |
| success | Execution completed with valid output and the required measurement evidence |
| unsupported | Runtime/target cannot execute the specified workload, shape, or dtype |
| unavailable | Device, dependency, driver, or required local artifact is unavailable |
| skipped | A policy/budget or user selection excluded this case; retain the reason |
| invalid_result | Work completed but correctness or numeric checks failed |
| failed | Preparation/runtime execution failed; retain phase and diagnostics |
| timed_out | Worker exceeded its deadline; no valid completed measurement claim |
| cancelled | User or session policy stopped this case |

These are proposed session outcomes, not new values for discovery's current status enum.
Session lifecycle is planned/running/completed/interrupted; completion does not mean all
cases succeeded. Report coverage counts by outcome. Distinguish never-started cases from
attempts that crashed. A supervisor can record a worker crash, then surface the failure;
do not translate unknown programming errors into routine unsupported outcomes.

## Timing policy

Keep smoke and comparison presets separate. Retain the current five-sample smoke default
as historical behavior. New comparison policies define a minimum measured duration,
minimum/maximum samples, warmup count or convergence rule, maximum warmup, and hard
deadline. Establish numeric defaults with a small pilot study before calling them stable.

Measure with a monotonic high-resolution clock. Require completion at the relevant timing
boundary for asynchronous runtimes. Separate input preparation, load/compile, transfer,
steady-state execution, and readback; measure end-to-end latency directly as its own
mode. Record cache state and compilation policy. A new worker is not proof of an empty
OS/driver cache; use precise labels such as new-session startup rather than true cold
start when cache state is unknown.

Single-request latency and sustained throughput use different loops. State operations
or items per sample, concurrency, queue depth, and throughput denominator. If very short
work requires blocked repetitions, retain block durations and invocation counts; do not
treat each inferred invocation as an independently measured sample. Validation is outside
compute timing unless the workload explicitly defines an end-to-end mode including it.
Keep correctness evidence separate from placement evidence and timing validity.

Preserve all raw samples in order. Report sample count, median/mean, dispersion, and
policy version; use percentiles only with an explicit estimator and adequate sample count.
No silent outlier removal. Calibration results and warmups are separately labeled.
Independent repeated sessions assess variability beyond repeated calls in one process.

## Scheduling, load, and instrumentation

Run cases serially with at most one workload worker active for the initial common session.
Preserve the profile's declared order by default. A profile may explicitly select seeded
shuffle/counterbalancing; preview and record the resolved order and policy. Order effects
and carryover are observations to investigate, not inferred causes. One worker is not the
same as one compute thread: request one thread for the initial baseline where enforceable,
record requested and effective thread policy, and retain unknown when unverified. A separate
explicit concurrency or multithreading experiment can later compare other settings.
Record thread settings, user-supplied power mode, charging state where available,
background-load observations, and cool-down policy. Unknown values stay unknown.

Later sustained-load workloads specify duration, duty cycle, concurrency, and stop limits.
The recommended future baseline records mandatory timing/outcomes and provenance with no
optional periodic telemetry. A versioned profile may opt into supported utilization,
temperature, power or memory sampling and permitted overrides. Record requested/effective
policy, provider, device/scope, units, interval, clock alignment and missingness. Sampling
can perturb timing: label instrumented runs, assess overhead with controlled paired pilots,
and treat policy changes as a comparability condition. Disabling monitoring does not prove
identical performance because cache, thermal, software and background conditions also vary.
Telemetry snapshots and time-series samples are distinct from trial durations. Absence of
optional telemetry must not block baseline measurement. This recommendation does not change
existing instrumentation or claim that a new collection mechanism is implemented.
Do not infer per-device energy from a system-wide wattage reading or promise universal
NPU utilization sensors. Mixed-device contention is a separate explicit experiment.

## Worker lifecycle, persistence, and recovery

Use a simple in-process CPU runner initially. Before accelerators or long suites, add a
bounded subprocess worker with typed serialized requests/outcomes, captured diagnostics,
and platform-tested termination/cleanup. The supervisor owns deadlines and cancellation;
native hangs require more than a thread timeout. Bound logs and drain output to avoid
deadlocks. Preserve completed attempts before starting the next case.

Reports owns the durable file protocol. Record a planned manifest first, write one
completed attempt artifact, then update the manifest without losing earlier outcomes.
Resume revalidates targets, artifacts, and environment. It never silently combines
changed conditions: changed configurations produce new case/attempt records. A missing
completion record remains interrupted, not success. Automatic retries are bounded and
visible; OOM must not silently shrink the requested shape.

## Milestones and acceptance

- E1 / G2 extension beyond M2 minimum: Typed plans, dry-run expansion, multiple cases, outcome accounting,
  budgets and sequential execution. Tests cover expansion, deterministic ordering,
  unsupported cases, no allocation before validation, and each case recorded once.
- E2 / before G3: Supervised worker, deadlines/cancellation, incremental persistence,
  and resume. Test worker death, partial output, stale manifest, duplicate attempts,
  and preservation of earlier results on Windows plus another target OS.
- E3 / G3-G5: Completion-aware comparison policy and native device runs. Fake clocks
  and adapters test timing boundaries; live runs establish practical repeatability.
- E4 / later: Bounded sustained load and optional telemetry with documented overhead.

All are proposed. Performance variation is evidence to report, not a unit-test threshold.

## Suites, challenges and trial budgets

[Suite contracts](suites_design.md) own H1-H5 protocols. The
[main vocabulary](../main_design.md#experiment-vocabulary-and-ownership-contract) maps trial
to attempt and separates recipe/case/session. Retain suite/version and scenario identifiers
in future plans; use existing W1 manifest semantics unchanged until a deliberate migration.

A challenge records requested target policy, thread pools/affinity where supported,
concurrency, queue/arrival pattern, data residency/cache policy, stage scope, and budgets.
The resolved case records participant configuration and effective controls with evidence.
Unsupported enforcement is explicit; a request for four threads is not proof of four
effective threads. Coordinate worker count and numerical-library/data-loader threads to
identify oversubscription. Do not change machine power settings implicitly.

Separate per-trial timeout, total session budget, work/sample/case limits, and memory
preflight. Each time budget declares its start boundary and included stages. A lifecycle
session budget includes preparation, warmup, compilation, execution and inter-case work;
reserve a bounded cleanup/finalization allowance and report any overrun. Never promise a
hard wall-clock bound without tested supervision/termination on the relevant platform.
An estimated allocation budget is distinct from an enforced memory cap or observed peak.
Account for concurrent replicas and shared/unified memory without double counting.

Adaptive size search is future work requiring recorded candidate bounds, selection policy,
runtime estimates and uncertainty, decision history, finite maximum cases/dimensions,
remaining session budget and stopping reason. Start with geometric candidates, refine near
an observed boundary, and retain skipped candidates. A quarter-time heuristic is not a
guarantee: doubling both dimensions quadruples entries, not elapsed time squared. Estimates
cannot establish untested completion, and observed trends may change at capacity thresholds.

For H2, persist every child job and the parent scenario. Measure total makespan directly
from the declared first-start boundary to last completion; retain per-job queue/service/end-
to-end latency and failures. Report aggregate completed-work throughput with denominator,
not a mean of per-job rates. Serialize isolated comparisons; intentional overlap is an
explicit scenario. Repeated jobs, staggered starts, partitioning and mixed lifecycle phases
are separate variants, not silently interchangeable implementations of one case.

Timeout means the declared operation did not finish within its allowed interval; it is a
lower bound on its completion time only when that interval actually observed that operation.
Cancellation/session exhaustion is distinct from per-trial timeout. Preserve unstarted
budget skips, OOM diagnostics, unsupported cases and partial quality/work evidence. Future
outcomes refine these reasons without adding new enum values to legacy schema 1.0 or W1.

## M3 bounded training protocol

The [M3 contract](../../../docs/m3_random_forest_design.md#timing-and-statistical-meaning)
owns the chosen trial/sample lifecycle. Each case fits one fresh forest, then measures
predictions using that model; repeated predictions are not training trials. Follow M2
preservation patterns without turning its specific runner into a generic engine. This
selected design implements neither hard deadlines nor automatic resume.

## CNN-EXPERIMENT-01 activation

On 2026-10-20 the owner authorized a bounded configurable CPU CNN stage.
The [CNN contract](../../../docs/cnn_experiment_design.md) owns its plans, generated images, SGD workload,
evidence and comparison limits. The task tree owns acceptance status.
Legacy defaults and formats remain unchanged. Desktop/package integration,
accelerators and the remainder of US6/H1-H5 are not activated by this stage.

## Configurable RF milestone selection

Historical selection: CE-DESIGN-01, 2026-10-20. Bounded RF implementation now exists;
the task queue owns remaining review status.
The [milestone contract](../../../docs/configurable_rf_experiments_design.md) owns
the bounded profile/preview/trial/report/interface requirements and source audit.
Resolution, slot ordering, bounded repeats and shared supervision belong to experiments.
The selection itself was planning-only; later implementation and evidence are linked
from the task queue. Native worker evidence does not close usability review.


### Configurable RF execution slice implemented

CE-PROFILE-01/CE-RUN-01 add strict immutable profiles/plans, shared-pool fresh trials,
versioned evidence and owned source-worker cancellation/recovery. The
[milestone implementation contract](../../../docs/configurable_rf_experiments_design.md#implemented-execution-slice-ce-profile-01--ce-run-01)
owns exact formats and limits. Legacy numerical defaults and validators remain unchanged.
Aggregation/export, HTML and public source commands now use these services. Desktop controls now use the same supervisor with background report finalization.
Both frozen launchers now support the shared private saved-plan worker route; native source evidence does not establish packaged or GUI acceptance.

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

## Minimum execution record

Accepted design direction, 2026-10-23. Each future suite adapter must explain what
started, completed, failed, was preserved and never ran. Existing records remain valid
under their original contracts; implementation requires an explicit compatibility plan.

| Record | Purpose | Owner |
| --- | --- | --- |
| Lifecycle events | Stage/trial transitions and cancellation acknowledgement | Experiments |
| Measurements | Timings, work, quality and optional telemetry with defined semantics | Benchmarks; report validation |
| Diagnostic logs | Failure context and traceback; not authoritative measurements | Worker/supervisor |
| Evidence checkpoints | Recover completed observations after interruption | Experiments; report persistence |
| Resumable model checkpoints | Model/optimizer/RNG state under a separate resume protocol | Workload/artifact contract; not implied by evidence checkpoints |
| Development acceptance evidence | Tests and native/package/review results | Dated session records |

Link records by session/case/trial and stage identifiers where applicable. Specify event
ordering, clock boundaries, partial work units, log/checkpoint size bounds and persistence
failure behavior in the selected implementation contract. Progress is workload-specific
(epochs, batches, stages, requests); do not invent percent completion or accurate ETAs.
An acknowledged cancel, forced termination, crash and never-started case remain distinct.
Final reports must be recoverable from saved evidence without re-executing workloads.
Diagnostic text is not parsed as the source of benchmark measurements.

Instrumentation/checkpoint overhead has declared inclusion boundaries. Sampling frequency,
source, units, missingness and scope accompany telemetry. A sampled maximum is not a
guaranteed peak. Exact shared event/checkpoint schemas and platform termination deadlines
are open design work, not guarantees supplied by this section.

## Composition and resource policy

Future profiles declaratively select workloads, order, configuration, varied/fixed axes,
repetition/seed policy and budgets. Resolve an immutable bounded plan before execution;
show case/trial counts, unsupported combinations and estimated resources. Ordinary profiles
do not execute embedded Python. External scripts may produce validated profiles.
Single-workload selection is a one-workload profile, not a separate engine.
Fixed protocol fields and permitted overrides are explicit; edited protocols become custom
variants. Hashes identify content, not proof against fabricated results. Cancellation always
remains available and required uncompleted work prevents a complete-protocol claim.

Distinguish timing-repeatability trials, varying model-seed trials, varying dataset trials
and repeated prediction samples. Record paired seeds and order where used. These are
different populations even when a UI uses the same repetition count.

Plan resource dependencies before execution: acquire before first consumer and release
after final consumer when policy allows. RAM residency, persistent cache and retained
trained models are separate choices. Record reuse versus regeneration and its stage times.
Reuse-efficient ordering can conflict with counterbalancing; the chosen policy must be
visible. Parent-owned deadlines, total budgets and cleanup allowances need native evidence
before enforcement is claimed. Estimates are not hard memory limits.

## Research integration references — 2026-10-25

The [research adoption map](../../../docs/research/adoption-map.md) records evidence and unresolved decisions. RI-02/06/07 connect timing boundaries, repetition populations and preserved failures to DESIGN-LIFECYCLE-01 and DESIGN-REPORT-01. The existing minimum-record and composition obligations stand; new shared states, recovery guarantees and wire formats still require those design decisions.

## Strategy 3 contract review — 2026-10-26

The [RF/CNN lifecycle contract](lifecycle_contract.md) maps actual worker states,
commit/recovery differences, ownership and proposed normalized evidence. It is the
DESIGN-LIFECYCLE-01 review candidate, not a new runtime guarantee. The
[bounded session proposal](session_composition_contract.md) remains conditional on
accepted lifecycle/report decisions; no mixed-family execution is implemented.
