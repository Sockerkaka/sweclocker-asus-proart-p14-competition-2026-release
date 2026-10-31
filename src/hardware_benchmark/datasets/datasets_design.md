# Dataset and artifact design

Parent: [main design](../main_design.md). Implemented: CPU arrays, RF tabular shared
pools, NumPy CNN and PyTorch CNN image recipes with split/content identities.
PyTorch CNN saves generated arrays; RF shares pools in memory. No common cache,
generation-only interface or retention manager exists. Those are accepted directions
below; workload-specific contracts and dated evidence establish current behavior.

## Terminology and session ownership direction — 2026-10-28

Use [canonical terminology](../main_design.md#experiment-vocabulary-and-ownership-contract)
and the [illustrated guide](../../../docs/benchmark_vocabulary.md). Dataset families group
related instances; a minibatch is a subset consumed together by a model. The future session
supervisor coordinates resource ownership and data lifecycle and may delegate preparation to
workers. Pass validated artifact references/identities and explicit compatibility/retention
rules between tasks; release owned resources only after the last consumer and worker exit.
This is future direction: existing RF pools and CNN arrays remain worker-owned as documented
in the [lifecycle source audit](../experiments/lifecycle_contract.md#4-resource-ownership-and-limits).

Support synthetic generation and, later, explicitly acquired curated datasets through
versioned recipes. Downloads require user action, source/rights/size/identity checks and
an offline/local-input path. Deleting acquired/generated dataset files or cache payloads is opt-in and limited to
recorded app-owned resources; routine process exit and temporary housekeeping still apply.
Never delete imported originals, user files or unrelated/shared caches. Persist provenance
and retention decisions even when an owned dataset is later removed. A profile may request
an acquisition policy; it must not assume a download, license or native runtime is available.

## Execution ownership

The [task tree](../../../agent-design-and-project-goals-documentations/task_tree.md) is the single active queue. Milestones below describe
capabilities, not automatically authorized tasks. Read only the selected task's contracts;
retain blocked/deferred distinctions and record native evidence separately from simulation.

## Competition scope and research provenance

Follow the [charter](../../../agent-design-and-project-goals-documentations/competition_rules_and_goals.md), especially its data-source
and prediction gates. M2 can reuse the current generator for a bounded size experiment;
extract a general input catalog only when concrete reuse requires it. I2 is optional P1,
and a real/quantized dataset expansion must not displace the P0 reporting work.

Keep source URL, access date, immutable identity, reuse/redistribution conditions,
attribution, and cleaning/join provenance with any adopted external data. Public access
alone does not establish reuse permission. The charter's shortlist is research context,
not an approved dataset or a selected prediction branch. Preserve notices in the release.

If MP authorizes prediction, audit observation units, independent systems/device models,
duplicates, missingness, target units, and permissible joins before training. Keep
repeated/related records in the same evaluation group and preserve raw data separately
from derived tables. Failed runs are not zero-speed labels; synthetic/LLM-generated
numbers cannot establish prediction accuracy. Do not make this catalog depend on training.

## Responsibility and boundaries

Own typed input specifications, deterministic synthetic generation, preprocessing
identity, and local model/dataset artifact manifests. Keep workload mathematics and
correctness criteria in benchmarks, device transfer in backends, and resource policy
in experiments. Start with a few functions/manifests, not a dataset management platform.

## Proposed input contract

An input specification identifies generator/version, seed, named inputs, shapes with
axis meanings, storage dtype, layout, distribution/range, and preprocessing version.
Examples: matrix M/N/K; image batch/channels/height/width; text batch/sequence length
with tokenization/padding policy. These are typed workload-specific variants, not one
array of dimensions whose meaning the reader must guess.

Record actual element/byte counts and a content digest when practical. A seed alone
does not guarantee identical bytes across generators, libraries, or backends. For strict
cross-device comparisons, generate canonical host inputs once and transfer or convert
them explicitly. Record the conversion and resulting digest/precision. A runtime-native
generator is a different preparation policy unless equivalence is demonstrated.

Presets should cover small overhead-dominated cases and larger compute/memory cases,
with explicit dimensions and budgets. Never scale a preset silently to fit a device;
record a separate case or a budget skip. Include degenerate/edge shapes in correctness
tests rather than treating arbitrary dimensions as valid for every model.

## Model and real-data artifacts

Record source, license/reuse conditions, immutable revision, format/opset where relevant,
file digest, expected size, input/output signatures, preprocessing, and provenance of
any export/optimization/quantization. A converted artifact has its own identity linked
to its parent. Record tokenizer, quantization/calibration recipe, and calibration dataset
identity when those influence results. Do not label a random-weight graph as pretrained.

Resolve local files before the measured run. Downloads are explicit preparation actions
with size checks and digest verification, outside timing and off by default in tests.
Caches live in a user-configurable data directory, not under installed source. Never
execute arbitrary model-supplied Python to load an artifact. Select formats/runtimes with
an explicit loading contract; reject unsupported artifacts with a useful reason.

Raw datasets, weights, tokens, and user documents are not embedded in benchmark reports
or sent to a server by default. Reports contain sufficient metadata/digests for provenance.
Unlabeled synthetic data can measure execution. Labeled synthetic tasks can support
quality claims limited to their declared generator/distribution; real-world task-quality
claims require representative labeled evaluation data. Neither proves general hardware
prediction accuracy.

## Resource and failure policy

Estimate host allocation, prepared input, and artifact storage before allocation/download;
pass device memory estimates to experiment preflight. Peak memory is a separate observed
metric, not promised by an array-size estimate. Shared/unified pools must not be double
counted as independent RAM and VRAM capacity. Missing assets, wrong checksums, unsupported
shapes, and invalid preprocessing fail preparation without producing timing results.

## Milestones and acceptance

- I1 / G2: Extract shared deterministic input specification only as the second workload
  needs it. Test seed reproducibility, shape/type validation, budgets, and content identity.
- I2 / G4: One pinned small model and preprocessing manifest; test checksum rejection,
  offline use, wrong signatures, and reproducible reference inputs.
- I3 / after G4: Add a small real dataset and an explicit quantized artifact variant,
  with quality/calibration provenance and licensing checked before distribution.

All are proposed. No broad model zoo or automatic download-on-import behavior.

## Generated dataset recipes for H1-H5

Use [suite contracts](../experiments/suites_design.md) for the experimental controls and
[main vocabulary](../main_design.md#experiment-vocabulary-and-ownership-contract) for names.
This section specifies proposed data metadata, not additional fields required in schema 1.0.

For tabular learning, name axes observations (rows) and features (columns), with targets
and split membership stored separately. For numeric kernels, axes are mathematical array
dimensions; do not label them training observations without a learning task. Images,
sequences, graphs and ragged records need their own axis/signature variants.

A recipe retains generator/version/library, RNG algorithm and seed policy, shape, feature
schema, distributions/ranges, correlation/conditioning, missingness, layout/strides and
representation. Materialized instances retain actual counts, payload bytes, auxiliary
bytes and digest or a documented identity limitation. Define seed derivation per dataset,
split and trial: equal numeric seeds do not guarantee nested samples or equal data across
different shapes. Declare whether comparisons use independent or nested generated samples.

Learning recipes additionally define target generation, task type, informative/redundant
feature counts, noise, class balance where applicable, and immutable train/validation/test
split policy. Fit learned preparation only on training data; retain fitted transforms and
apply them to held-out splits. Prevent leakage and preserve split/target identity. Shape
changes may alter learning difficulty even with equal entry counts; document that limit.

Dataset representation metadata must distinguish:

- Logical shape and values from physical storage; zeros in a dense array are not sparse storage.
- Dense layout/contiguity and copies from mathematical shape; transposing can change both.
- Sparse format, nonzero count/density, index dtype, value dtype, sorting/duplicate policy,
  and pattern. Report value/index/pointer bytes; equal density is not equal access behavior.
- Source mixed schema from prepared model input: encoders, categorical cardinality,
  missing-value rules, transformed feature count/dtype, fitted-transform identity and bytes.
- Ragged lengths and their distribution from padding/bucketing/masking and resulting tensors.
- Input bytes from targets, model parameters, activations, optimizer state, temporary buffers,
  and concurrent replicas; complete workload memory estimates require their owners' input.

H1 square growth and H3 equal-entry rectangles must be distinct recipe policies. For H3,
choose integer factor pairs of a fixed entry count; record any rounding as a different
count. (n-i)*(n+i) = n*n-i*i is not a constant-entry transformation. Match dtype to match
dense payload bytes; this does not guarantee equal model memory or computational work.

For H4, create canonical logical values before comparing supported dense/sparse forms.
Record any densification, copies or format conversion and their memory/timing costs; reject
unsupported sparse execution rather than hiding a conversion under a sparse-compute label.
For H5, keep numerical precision and mixed input schemas as distinct recipe variants.

Generation/preparation can be deliberately measured in their own workload stages; they
remain outside compute-only timing. Preflight generation, preparation expansion, targets
and conversions before allocation. A catalog may remain a few typed recipes until reuse
justifies a larger abstraction. Do not add new dependencies or downloads merely for H1-H5.

## M3 dataset recipe

The [M3 contract](../../../docs/m3_random_forest_design.md#generated-data-and-split-identity)
owns the selected float32 tabular recipe, learnable binary target, nested training prefixes,
separate fixed evaluation stream and canonical content identity. Its sizes are RF pilot
choices, not universal model signatures. Implemented in random_forest.py; native acceptance is linked from the task tree.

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
The new policy reuses the unchanged M3 master/evaluation recipe across selected sizes and trials.
The selection itself was planning-only; later implementation and evidence are linked
from the task queue. Native worker evidence does not close usability review.


### Configurable RF execution slice implemented

CE-PROFILE-01/CE-RUN-01 add strict immutable profiles/plans, shared-pool fresh trials,
versioned evidence and owned source-worker cancellation/recovery. The
[milestone implementation contract](../../../docs/configurable_rf_experiments_design.md#implemented-execution-slice-ce-profile-01--ce-run-01)
owns exact formats and limits. Legacy numerical defaults and validators remain unchanged.
Offline reports now validate these saved dataset identities; the milestone contract records
that reporting implementation and HTML browser-review gap. Public commands, desktop
controls and packaged workers now exist; visible GUI/browser acceptance remains open
in the task queue.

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

## Reuse and retention contract

Accepted direction, 2026-10-23; not implemented as a common resource service.
Share data instances only when signatures and semantics fit. Sharing an underlying task
with different preprocessing is a pipeline comparison; sharing seed/split policy across
unrelated modalities is methodological consistency, not identical data.

Cache identity includes generator/version, RNG/seed, splits, shape/axis meanings, dtype,
layout, preprocessing and content identity. A matching path or numeric seed is insufficient.
Acquisition validates identity before use. Generation, hashing/validation, persistence,
loading and device conversion have separate declared timing boundaries. Cached input
does not supply a new generation measurement.

| Resource | Proposed default | Optional behavior |
| --- | --- | --- |
| In-memory data | Prepare before first use; release after final consumer | Explicit resident-data experiment |
| Generated files | Temporary owned resources | Validated reusable cache or retained dataset |
| Trained models | Release after required evaluations | Retain selected/all trial artifacts with provenance |
| Imported user files | Read as user-owned input | Never delete through benchmark temporary cleanup |
| Measurements and metadata | Retain even when large payloads are removed | Traceable derived exports |

Cleanup must operate only on recorded benchmark-owned resources, including failure/cancel
paths; failures remain visible. Retain recipe/digest/consumer references and retention outcome.
Generation-only preparation should use the same recipes and manifest validation as runs.
Exact cache layout, eviction, concurrent-use protection, disk budgets and model formats
remain open. Do not infer OS-visible memory reclamation from deleting an object.

## Research integration references — 2026-10-25

The [research adoption map](../../../docs/research/adoption-map.md) records evidence and unresolved decisions. RI-05 connects existing identity/reuse obligations to DP-01–DP-11. Select workload-relevant properties with declared stages and units; the research profile is a proposal, not a new required production payload. DESIGN-SUITE-01 and the selected MEASUREMENT-01 slice own subsequent decisions.

## Strategy 3 contract review — 2026-10-26

The [lifecycle resource table](../experiments/lifecycle_contract.md#4-resource-ownership-and-limits)
and [bounded session proposal](../experiments/session_composition_contract.md) apply
this ownership contract to RF/CNN. RF pools and CNN images are distinct resources; a
shared numeric seed is not shared data. The proposal retains current evidence and
arrays by default and adds no cleanup/cache service.
