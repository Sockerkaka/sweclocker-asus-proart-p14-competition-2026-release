# Dataset-driven test suite contracts

Parent: [experiment design](experiments_design.md). Status: proposed research contracts,
2026-10-18. None of H1-H5 is implemented by this document. The fixed W1 numerical smoke
comparison remains the protected P0 implementation target; it is not full H1 capacity work.
[Task tree](../../../agent-design-and-project-goals-documentations/task_tree.md) owns activation/status; [charter](../../../agent-design-and-project-goals-documentations/competition_rules_and_goals.md)
owns release scope; [main design](../main_design.md#experiment-vocabulary-and-ownership-contract)
owns vocabulary. This document owns questions, controlled comparisons and interpretation.

## Common protocol and claim boundaries

Each suite definition must identify its stable ID/version, question, case-selection policy,
varied axes, held-fixed conditions, confounders, dataset/workload recipes, challenge and
participant resolution, timing stages, work/quality criteria, budgets/enforcement, independent
trial and within-trial sample policy, evidence schema, comparison rules and stopping reasons.
Preserve requested and resolved configurations. A test suite can contain several datasets
and workload recipes; its membership is not proof that results can be pooled or ranked.

Rows mean observations and columns mean features only for the tabular learning variants.
Numeric kernels, images and sequences use their declared signatures. Equal entries/bytes
are not necessarily equal operations, model size or learning difficulty. Measure effects
of the actual software/hardware path; no suite establishes an inherent hardware law.

Start with a controlled numeric recipe and one workload. The existing sum-of-squares can
test orchestration and numeric behavior; training claims require an actual training recipe.
Use [dataset metadata](../datasets/datasets_design.md#generated-dataset-recipes-for-h1-h5)
and [workload lifecycle](../benchmarks/benchmark_design.md#workload-lifecycle-and-training-contracts).
Do not introduce a universal framework merely to represent these conceptual dimensions.

Random values with independent random labels are computational stress, not evidence of
learning useful structure. Synthetic learning needs a declared target function, noise,
splits and quality metric. Claims stay within that task/distribution. A fixed-work result
and time-to-quality result are different measurements; neither is a hardware predictor.

Use bounded curated cases initially. Preserve a common fixed anchor set when adaptive
participant-specific exploration is later added. Detailed factorial/pairwise interaction
coverage is deferred until individual suites yield interpretable evidence; it is not a
current requirement. Counterbalanced/randomized order and independent repeats can assess
order effects; any fixed diagnostic order must be disclosed, as in W1.

## H1: Size and capacity

Question: how do runtime, observed memory and completion/quality change as input size grows,
and which tested sizes meet a declared budget? No assumed monotonic scaling law is required.

- Initial variation: square side length n using bounded geometric candidates; 16, 32, 64
  are illustrative, not new defaults. Also define later row-only and feature-only variants
  to separate the axes that a square sweep changes together.
- Hold recipe distribution/seed policy, precision, representation, workload/model recipe,
  stopping/timing policy and participant/challenge fixed except declared size changes.
  Record parameter-count and work-count changes induced by feature/row growth.
- Doubling n quadruples entries; runtime need not quadruple and is never inferred as
  previous elapsed time squared. Fit only a disclosed local estimate from completed
  candidates. Cache, utilization and memory thresholds can invalidate extrapolation.
- Search policy specifies minimum/maximum dimension, maximum candidates, trial timeout,
  session budget, memory preflight and refinement rule. A quarter-time trigger may guide
  candidate selection but is not proof the next case will fit or exceed a deadline.
- Near a limit, smaller steps may refine the tested interval. Record every decision and
  skipped candidate with reasons. Never silently shrink an OOM case or repeat until a
  preferred trend appears. Prediction-based stopping leaves untested uncertainty.
- Define "trainable": fixed epochs/steps completed with stated validity and observed
  quality, or a predeclared validation target attained. Specify whether budget includes
  initialization/preparation/evaluation. Fixed epochs do not imply equal work across sizes.

Report raw stage/trial timings, work counts, quality, estimated and observed memory, and
outcomes. Say "largest tested size meeting criterion under policy X", including the
repetition decision rule and tested gaps. A single noisy trial is not a reliable global
capacity claim. Timeout supplies only the lower-bound evidence justified by its clock
boundary; OOM and unstarted budget skips are different outcomes. Multiple per-trial
60-minute limits can take hours; a total session budget separately constrains scheduling.

Acceptance when activated: deterministic bounded candidate generation, checked memory
estimates, truthful budget enforcement, recorded decisions/failures/partial work, and a
reproducible curve or honestly inconclusive result. Adaptive training requires the training
contract and tested timeout supervision, not just a loop around the current CPU function.

## H2: Concurrency and lifecycle

Question: how do overlapping jobs change total throughput, per-job latency, memory and
stage contention compared with the same jobs executed serially?

- Baseline: a fixed set of J independent jobs with recorded data/model/seed identities.
  Vary allowed concurrency (for example 1, 2, 4); keep total jobs and per-job work fixed.
  Declare process/thread isolation, worker and library thread pools, shared caches/model
  copies, data residency, arrival policy and common resource limits.
- Start with identical job recipes. Synchronized starts and staggered arrivals are
  separate scenarios; record queue delay and actual stage overlaps, not just launch intent.
- Measure preparation/loading, training or inference and release as requested. Repeated
  lifecycle churn is distinct from reusing resident data/models for steady-state compute.
- Partitioning is a separate case: 16 arrays of n*n have the same entries as one 4n*4n
  array, but may have different model parameters, optimizer states and operations. Such
  a comparison measures the whole partitioning choice, not isolated scheduling overhead.

Report directly measured makespan, completed-work throughput and denominator, per-job
queue/service/end-to-end latency, completion/failure counts, combined peak memory where
observable, and stage evidence. A faster aggregate result can have slower individual jobs.
Do not average rates to derive system throughput or omit failed jobs to improve the score.
Keep process-launch overhead and instrumentation boundaries visible. Unknown reclamation
after release is not proof of a memory leak or successful OS memory return.

Acceptance: same-job serial/concurrent identity checks, bounded combined resources, child
and scenario records, cancellation/cleanup behavior, and native evidence of actual overlap
where claimed. Mixed CPU/GPU/NPU scenarios and large-vs-small partitioning are later variants.

## H3: Dataset shape

Question: at constant entry count, how does the observation/feature ratio affect this
workload? Improvement, degradation, nonmonotonic changes and inconclusive results are valid.

- Start with dense contiguous arrays of one dtype; choose integer factor pairs of E.
  Example E=1,048,576: 256x4096, 512x2048, 1024x1024, 2048x512, 4096x256. These are
  illustrative and must pass workload-specific preflight before execution.
- (n-i)*(n+i) = n*n-i*i changes size and belongs to a combined shape/size variant,
  not the constant-entry comparison. Equal entries match dense payload bytes only when
  dtype is fixed; targets/model/working memory can still differ.
- Keep distribution/seed policy, layout, work/stopping rules, participant and challenge
  fixed. Hold architecture recipe fixed but record actual parameter count, batch/update
  counts and learning difficulty assumptions. Never arbitrarily reshape targets or reuse
  a model incompatible with the new feature signature.
- Constant rows with changing columns and constant columns with changing rows are useful
  companion experiments, separately identified. Physical layout/strides and ragged inputs
  are separate variants with their own copy/padding/masking controls.

Report row/feature ratio, actual entries/bytes, model/work counts, stage timings, quality
and memory. Attribute conclusions to the workload plus implementation, not geometry alone.
Acceptance: verified constant-entry pairs, preserved dtype/layout, exposed induced changes,
and retained valid/inconclusive outcomes. Do not test for mandatory gradual degradation.

## H4: Sparsity and access patterns

Question: how do storage representation, density and nonzero arrangement change resource
use and execution? Sparsity can reduce transfer/storage costs or increase indexing costs;
it is not inherently a way to force loading bottlenecks.

- Hold logical shape, precision, logical values per matched dense/sparse comparison,
  workload semantics, target and policy fixed. Vary density in separate datasets; compare
  dense-with-zeros against a supported sparse representation of the same logical data.
- Record sparse format, value/index/pointer bytes and dtypes, nonzero count, ordering and
  duplicate semantics. For pattern cases hold density fixed while varying clustered,
  banded/block or scattered positions; do not conflate density with locality.
- Disclose conversion, sorting, densification, transfer and caching costs. A sparse input
  converted to dense for execution is a conversion/dense pipeline case, not sparse compute.
  Unsupported sparse operators remain unsupported rather than receiving hidden fallback.

Separate data-movement cases vary chunk size, access order, transfer frequency, residency,
prefetch and allocation reuse while keeping logical work approximately fixed and recording
any differences. Specify host/device/storage source and distinguish loading from transfer
and cleanup. Sparse arrays alone do not isolate I/O or allocator behavior.

Acceptance: matched logical-value correctness, byte accounting, transformation evidence,
supported-operation checks and separate timing boundaries. No deliberate uncontrolled OOM
or resource exhaustion is needed; preflight and bounded workloads remain mandatory.

## H5: Data types and preparation

Question: how do numerical precision and heterogeneous source columns affect different
stages? Define two independent cases rather than one arbitrary mixture.

1. Numerical precision: vary supported storage/compute/accumulation types under a recorded
   conversion policy, with the same logical task, shapes and declared numerical/quality
   tolerances. Low precision may change model outputs or convergence. Quantized model
   artifacts require calibration/provenance; do not assume INT4 is a generic array dtype.
2. Mixed schema: begin with controlled numerical and categorical columns; vary proportions
   or categorical cardinality while recording distributions and missingness. Freeze the
   encoding/imputation/scaling pipeline; fit transforms only on training data. Add strings,
   timestamps or other types only with explicit semantics and a concrete workload need.

Record source schema/bytes and transformed feature count, dtype, representation/bytes and
fitted-transform identity. Equal source columns do not imply equal model-input dimensions.
Separate generation/parsing/preparation from training/inference, with a directly measured
end-to-end mode if useful. A model accepting categorical data natively is a distinct pipeline
from one using one-hot encoding; declare the varied pipeline rather than hiding it.

Acceptance: reproducible recipes, valid conversions, leakage-free preparation, observed
expansion and stage costs, plus correctness/quality criteria suitable for each precision.
Random datatype selection must be seeded and constrained if used; it is not the initial
controlled comparison and cannot substitute for a learning-task specification.

## Activation decisions and evidence checklist

Before implementation, select the exact workload/model/task, runtime, bounded candidate
sizes, resource defaults, fixed-work or quality target, independent trial count/acceptance
rule, seed policy and typed evidence format. These values are intentionally not frozen by
illustrative examples. Record consequential decisions in the owning contract/task; ordinary
implementation details can be resolved within authorized scope without repeated approval.

Every completed suite slice retains recipes, commands, source/software versions, participant
evidence, requested/effective challenge, raw results, rejected/unstarted/partial cases and
interpretation limits. Automated tests establish contract behavior; native trials establish
observed performance. Neither an expected slowdown nor a preferred winner is acceptance.
Do not change schema 1.0, W1, or official release gates as an incidental consequence.

## CNN-EXPERIMENT-01 activation

On 2026-10-20 the owner authorized a bounded configurable CPU CNN stage.
The [CNN contract](../../../docs/cnn_experiment_design.md) owns its plans, generated images, SGD workload,
evidence and comparison limits. The task tree owns acceptance status.
Legacy defaults and formats remain unchanged. Desktop/package integration,
accelerators and the remainder of US6/H1-H5 are not activated by this stage.

## Configurable RF milestone selection

Selected 2026-10-20; design/task planning only in CE-DESIGN-01.
The [milestone contract](../../../docs/configurable_rf_experiments_design.md) owns
the bounded profile/preview/trial/report/interface requirements and source audit.
This bounded size/repeat policy does not activate adaptive H1 or the remaining H2-H5 protocols.
Implementation requires separately authorized task stages; this selection is not
source, runtime, packaged or usability acceptance. The task queue owns status.

## Research integration references — 2026-10-25

The [research adoption map](../../../docs/research/adoption-map.md) records evidence and unresolved decisions. RI-05/08/10 map property controls, bounded coverage and separate execution tracks to future suite decisions. H1-H5 remain proposed and gated. Neither the research suite nor its synthetic selection example activates a suite or establishes empirical minimality.

## Strategy 3 contract review — 2026-10-26

The [bounded RF-then-CNN proposal](session_composition_contract.md) prepares
DESIGN-SUITE-01 after the lifecycle/report decisions. It preserves family-specific
plans and independent evidence, with explicit outer stop/retention policy. It is a
conditional draft; H1-H5 and mixed-family runtime work remain gated.
