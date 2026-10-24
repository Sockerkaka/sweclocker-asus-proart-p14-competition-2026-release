# M3: a bounded random-forest training pilot

Status: implemented and accepted on 2026-10-19 following explicit user authorization.
The [acceptance record](../diary/sessions/2026-10-19-m3.md) distinguishes automated checks,
the three native invocations, core-only verification and remaining limits. The task tree
owns task states; this document owns the frozen recipe and protocol. Historical planning
evidence remains in the 2026-10-18 design record.

## Purpose and user outcome

Question: on one recorded CPU environment, how does increasing training-data volume
affect the time to fit a bounded random forest, prediction latency on a fixed evaluation
set, and held-out classification accuracy?

One command runs three cases and writes readable Markdown plus versioned JSON.
The reader should be able to identify the dataset, what was trained, which stages were
timed, what succeeded or failed, and what the observations do not prove. This is the
first actual ML training workload, not the separate hardware-performance predictor.

Keep the M2 numerical comparison intact. M3 is a P1 extension, not a new prerequisite
for the P0 competition release. Protect study time and release preparation; do not add
a universal suite framework, GPU/NPU, model zoo, hyperparameter search, automatic uploads,
GUI, serialized model loading, or adaptive stress/capacity search.

## Fixed pilot recipe

Implemented identifiers: workload `sklearn_random_forest_classifier:1.0`,
dataset recipe `rf-linear-labels-v1`, and policy `rf-training-size-v1`. The policy describes
a fixed recipe, not equal computational work across sizes. Model structure remains
data-dependent even with a fixed tree count and maximum depth.

| Setting | Decision |
| --- | --- |
| Training sizes | 1,024; 4,096; 16,384 rows, serial ascending order |
| Input signature | Dense C-contiguous float32, 16 numerical features; no missing values |
| Labels | Binary uint8 labels, values 0 or 1, stored separately from features |
| Evaluation set | 2,048 rows, same 16 features and target rule; fixed across cases/trials |
| Model | scikit-learn RandomForestClassifier, CPU |
| Trees / maximum depth | 32 / 8 |
| Main parameters | criterion=gini, bootstrap=True, max_features=sqrt, n_jobs=1, warm_start=False |
| Other bounded recipe settings | min_samples_split=2, min_samples_leaf=1, min_weight_fraction_leaf=0.0, max_leaf_nodes=None, min_impurity_decrease=0.0, max_samples=None, class_weight=None, ccp_alpha=0.0, oob_score=False; no monotonic constraints |
| Forest seed | 314159, reset for every fresh estimator |
| Training samples | One fresh estimator and one complete fit per case per invocation; no training warmup or continued fitting |
| Prediction samples | One untimed warmup, then five separately timed predict_proba calls on the whole evaluation set |
| Native pilot | Three separate command invocations: nine fresh fits in total |

Record the complete resolved estimator parameters from the pinned supported version,
including defaults not listed above. Changed semantics need a new recipe/policy identity.
This algorithm builds trees; it does not use gradient descent, epochs, or a learning rate.
`n_jobs=1` requests one forest job; it is not proof that the entire process uses one CPU
thread. Record numerical-library thread environment and effective information where
observable; never silently change machine-wide settings.

## Generated data and split identity

Use NumPy Generator with explicit PCG64: seed 42 for a master training pool of 16,384
rows and seed 43 for the separate evaluation pool. Generate float32 uniform values in
[0, 1), then apply x = 2*x - 1 with declared float32 in-place operations. For each row,
compute the score in float64, with the fixed left-to-right expression:

`score = ((x0 + 0.5*x1) - 0.25*x2) + 0.125*x3`; label is `1 if score > 0 else 0`.

Four features determine the target; the other twelve are irrelevant. No label noise,
normalization, data-driven feature selection or fitted preprocessing is added. This
simple learnable task is deliberately transparent; it is not representative real-world data.

Generate each master pool once per invocation. Training cases use nested prefixes of
the training pool, not separately generated unrelated problems. Evaluation samples
come only from the separate evaluation pool and are never passed to fit or used to
select hyperparameters. Distinct seeds define separate streams, not a mathematical
promise of no coincident random row; verify no exact cross-split row overlap in this
fixed materialized recipe and reject a detected overlap rather than reseed silently.

Retain recipe/version, RNG and library versions, seeds, shape, dtype, layout, class
counts and content hashes for each feature/target array. Hash a documented canonical
header plus C-order little-endian bytes, using SHA-256; freeze header encoding in the
data task and enforce it in the schema task. A seed alone is insufficient to certify
identity across environments.
Prepared per-case arrays are explicit C-contiguous copies of the prefixes; account for
their bytes and preparation time. Never alter master/evaluation data during training.

Both classes must be present in each selected train/evaluation split. The baseline
predicts the majority class from that case's training labels (tie -> class 0), scored
on the same held-out evaluation set. Do not select the baseline using evaluation labels.
The evaluation set is for this predeclared comparison, not repeated model tuning. A
later tuning experiment must reserve fresh evaluation data and identify its new policy.

## Timing and statistical meaning

Use monotonic high-resolution timing. Record durations in seconds, with explicit
sample counts and phase boundaries. Do not subtract guessed overhead or sum overlapping
stages to claim total latency.

| Stage | Timed work | Excluded / interpretation |
| --- | --- | --- |
| Session data generation | Generate both master pools and labels once | Hardware discovery, hashes and split validation outside; not three per-case generation samples |
| Case preparation | Copy the training prefix and labels into declared contiguous arrays | Hashing and input validation outside; evaluation array is already resident |
| Model initialization | Construct one fresh estimator | Imports and dependency checks outside; construction is not fitted-model loading |
| Training | The complete fit call, including internal validation, conversions and tree allocation | External data preparation, prediction and evaluation outside |
| Prediction | Each complete predict_proba call including its returned probability-array allocation | One warmup excluded; external output checks and metric calculations outside |
| Evaluation | Derive predicted labels and compute the declared metrics from the final validated probability output | No extra hidden prediction call; not included in prediction latency |

Capture each completed stage even if a later one fails. Failed/interrupted stages do
not produce successful latency samples. Cleanup is attempted but no memory-release
timing, peak-memory measurement, true cold-cache claim or load/unload measurement is made.
Release each estimator before advancing; references disappearing do not prove RAM was
returned to the OS. CLI wall time, if recorded, must be explicitly separate.

There is one fit duration per trial. Five prediction samples share a fitted model and
are not five training trials. Each native invocation starts fresh models with the same
data/forest seeds; these repeated-execution trials investigate system variability, not
different random datasets or independent predictive generalization estimates. Do not
average training and prediction into one score or pool samples across different models.

## Validation, quality and resources

Preflight policy membership, counts, signatures, finite features, legal labels and byte
estimates before model work. Keep a 16 MiB budget for explicitly managed dataset/target/
preparation/validation arrays; enumerate simultaneously resident arrays and conversion
buffers in the implementation estimate. At the largest case, training feature payload
alone is 1 MiB and evaluation features are 128 KiB. Forest/runtime/allocator memory is
additional and unknown; this budget is not a whole-process cap.

At most 32 trees of depth 8 permits at most 16,352 binary-tree nodes in this recipe;
record actual tree count, total node count and observed maximum depth after fit. These
checks bound structure, not elapsed time or exact model bytes. Fixed three cases, one fit
each and five prediction samples bound requested work. There is no enforced hard timeout;
supervised workers are a separate requirement before risky or long-running expansion.

Verify fitted classes [0, 1], tree count/depth/node bounds, output shape (2048, 2), finite
probabilities within [0, 1] and row sums within absolute tolerance 1e-6. Validate every
prediction sample outside its timing. Predictions use classes[argmax(probabilities)];
ties select class 0. Same-estimator repeated outputs must agree within 1e-12 absolute
tolerance, rtol=0, under this pinned CPU recipe. Disagreement is an invalid result, not
a fast success; do not demand byte-identical models across library versions/machines.

Record accuracy, correct/evaluated counts, 2x2 confusion matrix (true rows, predicted
columns, class order [0, 1]), training-majority baseline accuracy and accuracy delta.
Metric identities must recompute consistently. Basic output validity is distinct from
learning quality: accuracy below baseline is retained with an explicit warning, not
converted to a runtime failure or silently excluded. Do not promise monotonic accuracy.

Native acceptance requires interpreting the quality results. Positive deltas in the
three trials for each size provide basic evidence that this recipe learns the synthetic
task. If that check fails, retain the results and hold M3-PILOT-01 in review for diagnosis
or an explicit documented scope decision; do not rerun until success or tune on this
evaluation set. Unit tests use controlled examples and exact metric arithmetic, not
fragile speed thresholds or an arbitrary accuracy requirement on arbitrary random data.

## Runtime and reuse boundaries

First verify Python/interpreter architecture and compatible scikit-learn/SciPy/NumPy
wheels. Existing native evidence is Windows ARM64 hardware with an AMD64 Python build;
hardware architecture alone does not select a runtime. Select and record exact tested
versions and dependency identities during M3-ENV-01, not by guessing compatibility now.
Use an optional `ml` dependency extra; original core installation must remain sufficient
for M1/M2 and for reading saved M3 reports. No scikit-learn import in core discovery,
legacy commands, or offline readers; no install/download triggered by execution.

| Existing component | Reuse | Boundary |
| --- | --- | --- |
| discovery.report.collect_report / validate_report | Existing hardware schema and validation | Inventory is not measured ML execution or effective thread evidence |
| storage.save_result_json | Strict JSON and exclusive creation | Serialization is not schema validation; partial writes remain possible |
| benchmarks.cpu_baseline.summarize_timings | Existing finite timing statistics where semantics match | Do not reuse CPU mathematics, BenchmarkConfig, checksum rules or NumPy payload |
| reports.reader / validation helpers | Bounded JSON parsing, exact fields, finite values, limits | Extract a shared parser only if necessary, with M1/M2 regression tests; never force RF through read_run_report |
| reports.markdown formatting helpers | Escaping, units, table formatting | M3 owns new stage/quality content and renderer version |
| experiments.cpu_comparison and reports.comparison | Reference pattern for immutable plans, attempts and groups | Fixed three-size numerical policy/types are not an ML engine; no wholesale generic rewrite |
| cli.main dispatch and test layout | Small new commands and unit/integration organization | Preserve all legacy syntax, exit behavior, fixtures and formats |

Suggested additions live in datasets/ (recipe), benchmarks/ (RF workload), experiments/
(RF orchestration), reports/ (new schema/reader/summary), and a thin CLI module. These
are ownership suggestions, not a demand for a class hierarchy or a plugin framework.

## Report and command contract

Use separately discriminated format/version pairs: `rf_training_plan`,
`rf_training_trial`, `rf_training_manifest`, `rf_training_summary`, initially version
`1.0`. They do not replace RunReport schema 1.0 or the M2 cpu_size_comparison formats.
M3-SCHEMA-01 freezes exact typed fields, units, bounds and fixtures before the runner.

Required content: policy/workload/data identities; full requested/resolved config;
separate comparison/case/trial IDs; source revision plus dirty-source evidence; native
or simulated provenance; host label; hardware snapshot; application, Python, interpreter
architecture, NumPy/scikit-learn/SciPy/joblib versions and recorded thread context;
UTC lifecycle timestamps; input hashes/counts/class counts; model parameters/structure;
completed stage samples; validation and quality results; warnings/failure phase/reason.
Requested environment is separate from observed environment; unavailable fields are null.

Plan every case before execution. Save each trial before starting the next, preserving
raw evidence. Successful trials require all requested stages and validations. Completed
but invalid output is `invalid_result`; expected runtime failure is `error`; interruption
is explicit. Manifest-only unavailable/rejected/not_run/write_failed outcomes carry
reasons and no invented successful report. Capture partial completed stages where a
trial file can be saved. A write failure stops later work. Abrupt termination may leave
only the plan and earlier files; no resume or crash-atomicity promise. Unexpected coding
errors surface rather than becoming an unsupported-device result.

Expected errors must be enumerated at dependency/preparation/model boundaries. Do not
catch every Exception or every ValueError around the whole pipeline. Define empty/error
field relationships, preserved warning order, unsupported-version handling and producer/
reader agreement in schema tests. Reuse R1 import resource limits; reject duplicate keys,
non-finite values, unsafe/symlink-escaping references and inconsistent IDs/digests.
Malformed reports stay visible with no metric contribution; valid low-quality results
remain included. Summary recomputation verifies arithmetic, not that training really ran.

Comparison varies training rows and resulting training-data identity/class counts/model
structure. It holds evaluation digest, feature/target recipe, model hyperparameters,
seeds, dtype, timing policy, host/hardware/runtime and thread context fixed. Separate
mismatches with reasons; never group solely by host label or compare RF timing to M2
as one workload. Show training time, prediction batch latency, accuracy/baseline and
failures prominently; stage details and raw samples stay accessible. No invented confidence
intervals from three trials; deterministic JSON/Markdown from unchanged saved inputs.

Implemented commands:

```text
hardware-benchmark compare-rf --host-label LABEL --source-revision REV --output-dir DIR
hardware-benchmark summarize-rf COMPARISON_DIR --output-dir NEW_DIR
```

The run command uses only the fixed preset; arbitrary model/shape/parallel flags are
deferred. Exit 0 means all cases completed with valid outputs, even if quality warnings
exist; 1 means unavailable/rejected/error/invalid/interrupted cases or I/O/import failure;
2 means invalid CLI syntax. Offline export never fits, discovers hardware, imports the
ML runtime or loads model weights. Original files and existing outputs are not overwritten.
No trained-model pickle/joblib artifacts are needed: reproduce models from recipe/seed
and record their structural/output fingerprints. Serialization/reload is later work.

## Implementation and evidence gate

The task tree splits runtime feasibility, data, schema, workload, orchestration/reporting
and native pilot into separately reviewable tasks. Default core tests must work without
the ML extra; missing-runtime behavior is tested explicitly. Tests that actually need
scikit-learn are clearly marked and must run, not skip, in the ML acceptance environment.
Full pytest, strict Pyright, Ruff lint/format and M1/M2 regression checks are required at
the milestone gate. Tiny deterministic fits are correctness tests; large pilot cases
remain native evidence rather than timing-threshold CI tests.

Native evidence: three fixed invocations, original artifacts/hashes, exact commands,
source/dependency identities, fit durations and within-model prediction distributions,
between-invocation variability, quality/baseline discussion, failures and known limits.
The original core commands and offline M3 export must work in an environment without
the ML extra. A second computer is useful optional evidence, not a completion prerequisite.
Record a short learning note explaining tree-building versus gradient descent, row versus
feature counts, leakage prevention, and why repeated prediction is not repeated training.

API reference checked during design: [RandomForestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html).
Recheck supported installation versions at M3-ENV-01 using the
[official installation guide](https://scikit-learn.org/stable/install.html).

## Implemented wire format and dependency decisions

The optional extra pins scikit-learn 1.9.1, SciPy 1.18.1, joblib 1.6.0 and
threadpoolctl 3.7.0. Native acceptance used NumPy 2.5.4 and Python 3.14.7, AMD64
interpreter build on Windows ARM64 hardware. Other runtime/platform combinations are
not native-verified. `runtime.versions.architecture` records platform.machine(); the
interpreter compiler string separately identifies the AMD64 Python build. Thread-pool
inventory is observed configuration, not a claim about measured thread utilization.

Canonical array hashes encode compact sorted ASCII JSON with exactly `dtype`, `order`
and `shape` keys, followed by one LF and C-order little-endian array bytes. Shapes are
JSON arrays; dtype uses NumPy dtype.str (`<f4`, `|u1`, `<f8`); order is `C`.
Managed-array estimates enumerate resident master/evaluation, prepared training, and
4 MiB scratch for hash serialization, sorting, validation and prediction/metric arrays.
This remains an estimate excluding forests, Python objects and numerical-library memory.

The exact executable wire contracts live in
[rf_validation.py](../src/hardware_benchmark/reports/rf_validation.py). Version 1.0 records:

- Plan: format/version, comparison ID, UTC creation time, context and ordered case IDs/rows.
- Context: host label, caller-declared source revision plus hashes of executing Python
  sources, native/simulated provenance, validated hardware snapshot, runtime versions/thread
  context, and complete requested recipe. Revision text is a declaration, not Git attestation.
- Trial: format/version, comparison/case/trial IDs, rows, UTC start/finish, context,
  status/phase/reason/warnings, training/evaluation metadata, resolved parameters,
  observed structure, completed-stage statistics, quality, probability-output hash,
  and number of validated outputs (warmup included). Error records retain only completed
  stage samples; partial prediction sampling can retain fewer than five validated samples.
  Invalid resolved parameters are retained only for an initialization invalid-result;
  they cannot contribute successful measurements.
- Manifest: format/version, comparison ID, finish time, shared generation seconds or
  null, and all three outcomes with status/reason/report reference/file SHA256/trial ID.
  Manifest-only outcomes have null report/hash/trial ID. Interrupted/write-failed attempts
  stop later cases. An unavailable runtime never installs anything automatically.
- Summary: format/version/renderer, comparison ID/context, shared generation seconds,
  held-fixed groups and visible cases with stage samples, quality, warnings and exclusion
  or mismatch reasons. Regeneration always reads the authoritative plan/manifest/trials;
  it never treats an imported summary as raw evidence or deserializes model files.

Schema keys are exact; CPU formats remain unchanged. Bounded decoding and safe paths reuse
R1/M2 helpers. Malformed trial files contribute no measurements. Valid failure records
can display completed-stage evidence but do not enter successful comparison groups.
Unexpected coding errors surface, leaving the plan and earlier reports; only explicit
MemoryError/OSError, user interruption, data/output validation failures and dependency
unavailability are converted at their respective execution boundaries.

Tests and the requirement-to-test mapping are recorded in the acceptance diary. Summary
and export integration cases share `test_rf_comparison.py` instead of separate modules.

## Configurable RF milestone selection

Selected 2026-10-20; design/task planning only in CE-DESIGN-01.
The [milestone contract](configurable_rf_experiments_design.md) owns
the bounded profile/preview/trial/report/interface requirements and source audit.
The fixed M3 v1 recipe/commands remain authoritative; the new policy does not weaken their validators.
Implementation requires separately authorized task stages; this selection is not
source, runtime, packaged or usability acceptance. The task queue owns status.
