# Report, persistence, and comparison design

Parent: [main design](../main_design.md). Workload semantics belong to
[benchmarks](../benchmarks/benchmark_design.md); session lifecycle belongs to
[experiments](../experiments/experiments_design.md).

## Terminology and output direction — 2026-10-28

Use the [canonical vocabulary](../main_design.md#experiment-vocabulary-and-ownership-contract)
and [illustrated guide](../../../docs/benchmark_vocabulary.md). Preserve requested and
resolved plans, attempt outcomes, data/measurement provenance and raw samples as supported
by each format. A future session overview may reference immutable family-specific evidence;
it does not imply that one universal JSON format, upload client or aggregate score exists.

The user values detailed local machine-readable evidence, a concise Markdown account and an
interactive offline HTML explanation. A future upload must preview an explicit allowlisted,
privacy-reviewed payload; a detailed local JSON file is not automatically anonymous. Curves,
means and standard deviations must declare their observations, units and sample/trial counts;
fits are descriptive only within shown ranges and do not establish causal bottlenecks.

## Competition release priorities and evidence

The [charter](../../../agent-design-and-project-goals-documentations/competition_rules_and_goals.md) makes R1 the M1/P0 deliverable.
Render useful Markdown from existing schema 1.0 before building a new session format.
M2 may identify bounded cases in a small external manifest referencing unchanged run
files; a full R2 format/recovery engine is not required unless the selected slice needs it.
Never claim interrupted-write or resume guarantees beyond those actually implemented.

M5 acceptance includes a sanitized real example JSON/Markdown pair, exact reproduction
command/configuration, source revision, sufficient dependency/runtime identities, and
supported-platform limitations. Keep raw evidence immutable and backed up separately.
Sanitization creates a traceable public derivative, not a replacement for original data.
Synthetic fixtures must be labeled and never presented as native benchmark evidence.

Public summaries must distinguish measured, predicted, simulated, theoretical, unknown,
and unsupported values. A future predictor uses a separate versioned result contract
with model/dataset identity, evaluation evidence, and limitations; never insert estimates
into measured sample arrays. Benchmark JSON is not the competition AI-usage ledger.

An optional database is a rebuildable index over authoritative artifacts. Start with
files; use SQLite only for useful queries, and PostgreSQL/MLflow only with justified need.
Submission evidence preservation and a Swedish narrative require no report-upload API.

## Current implementation and target ownership

Current code remains in sibling `reporting.py` and `storage.py`. `collect_run` validates
configuration, discovers hardware, executes the NumPy baseline, and assembles combined
schema 1.0. Storage serializes strict JSON before opening a new file exclusively.
The reports package now implements the R1 combined-report reader, validator, Markdown
renderer, and offline export command. M2 adds `comparison.py` for bounded plan/manifest
import, validated grouping and deterministic JSON/Markdown comparison summaries under the
[W1 contract](../benchmarks/benchmark_design.md#w1-comparison-contract). The runner lives
in `experiments/cpu_comparison.py`. A general session schema remains proposed.

This directory owns the R1 validator, reader, renderer, and export command. Future
comparison and session persistence services also belong here. Existing orchestration
and JSON writing remain in the sibling modules; R1 does not relocate them.

## Existing contract to preserve

Schema 1.0 includes run ID, UTC timestamps, hardware schema 0.1, software versions,
requested configuration, benchmark success/error, and warnings. Exact implemented
fields live in `reporting.RunReport`; benchmark payload fields live with the workload.
Recognized allocation/output-validation failures retain request and hardware metadata.
Partial discovery does not block CPU execution; unrelated programming errors surface.
Thread environment settings do not establish an effective runtime thread count.

Strict JSON rejects non-finite numbers and unsupported values before destination creation.
Exclusive creation prevents overwriting old results, but a disk failure may leave a
partial new file. Serialization alone is not validation of an imported report's schema.
Current CLI exits are 0 success, 1 benchmark/storage failure, 2 invalid arguments.
Define new multi-case exit semantics with the suite CLI rather than changing these silently.

## R1 reader contract

Status: implemented and accepted on 2026-10-18. Task scheduling and completion evidence live in
[task_tree.md](../../../agent-design-and-project-goals-documentations/task_tree.md). Preserve existing writer/workload/schema semantics.
The following choices are local product policy, not requirements imposed by a JSON standard.

### Interfaces and boundaries

Implemented modules: `reports/validation.py`, `reader.py`, `markdown.py`. Public functions:
`validate_run_report(value: object) -> RunReport`, `read_run_report(path: Path) -> RunReport`,
`render_run_markdown(report: RunReport) -> str`. The renderer trusts already validated
application data; the reader calls validation. TypedDict is not runtime proof for external
callers. Do not move the existing writer or orchestration merely to implement these APIs.

Use `ReportValidationError(ValueError)` with a stable `field_path` for schema failures,
and `ReportReadError(ValueError)` for decoding/JSON/import-limit failures with source/phase
context. Preserve native `OSError` subclasses for missing/permission failures; CLI translates
them to actionable messages. Chain original causes. Avoid exception classes per field.
Reuse discovery validation and prefix its field context; do not duplicate hardware schemas.
If its current errors lack a nested path, at minimum identify `hardware` plus the original
message, documenting the limitation rather than guessing a path.

### Bounded parsing policy

- Maximum file bytes: 8 MiB. Read at most limit + 1 bytes; do not rely only on a prior stat.
- UTF-8 strict decoding; accept one leading UTF-8 BOM for compatibility. Never rewrite input.
- Maximum object/array nesting: 32, root depth 1. Check before JSON decoding using a bounded
  string/escape-aware depth scan; do not implement a second JSON parser. Decoder owns syntax.
- Maximum elements per container: 10,000; maximum total visited values: 100,000 (including object keys); maximum
  string length: 65,536 characters; maximum samples in each timing array: 10,000.
- Reject duplicate object keys and NaN/Infinity JSON constants. A JSON numeric exponent
  that decodes to infinity is also rejected by finite-number validation.
- Enforce container/node/string bounds before detailed traversal or statistical computation.
  Pure validation of an already decoded object must enforce depth/node bounds too, using
  bounded traversal so cyclic/deep Python structures fail rather than hang.

These are reader resource limits, not new workload limits. An otherwise writer-produced
file exceeding them is rejected with a limit message, not described as a new schema version.
Changing limits requires updated boundary fixtures and the recorded contract decision.

### Supported schema and invariants

Accept only string schema `1.0` and its current CPU workload payload. Exact fields at each
record follow current TypedDict definitions; nested hardware follows its existing validator.
Required/nullable are distinct. Reject extra fields, coercions and bools used as numbers.
Preserve supplied values and order; do not strip, repair, regenerate IDs, or replace summaries.
Accept finite JSON ints or floats for timing/checksum numeric fields, excluding bool.

Run IDs are nonblank strings, not required UUIDs: the producer uses UUIDs, but the reader
does not invent a stricter historical identity requirement. Parse UTC-aware start/end
timestamps. Do not reject reversed wall-clock order alone: clock adjustment is possible;
the renderer must flag it and must not derive elapsed benchmark duration from wall time.

Validate request counts/ranges/budgets according to current `validate_config` semantics.
On success, result/error are non-null/null; on error they are null/nonblank text.
An error report still has a valid request. For the supported successful payload require:

- Name `numpy_cpu_sum_of_squares`, workload version `1.0`, backend `numpy`, requested/actual
  device `cpu`, dtype `float64`, generator `PCG64`, and current timed-region descriptor.
- Shape matches requested rows/columns. Seed, warmup/measured counts and both budgets
  agree with the request. Input bytes = rows * columns * 8; estimated working bytes =
  input bytes * 2; both fit the request budgets. Zero warmups are valid; zero samples are not.
- Workload sample count equals measured runs; dataset-generation samples count is one.
  All samples are finite and nonnegative. Recompute mean/median/min/max using the existing
  statistical meaning; compare stored values with rel_tol 1e-12 and abs_tol 1e-15 seconds.
  Reject mismatch; do not replace values or claim this tolerance measures clock accuracy.
- Checksums are finite; declared absolute/relative validation tolerances are both 1e-12,
  and stored checksum/reference satisfy that policy. This validates recorded consistency,
  not proof that the computation really happened on the declared hardware.
- Software fields follow current types; unknown effective thread count and nullable
  environment values remain unknown. psutil version belongs in release evidence for now.
  Warning values are strings. Do not require newly invented metadata in old reports.

Freeze a field-to-case table in fixture provenance, with values at/over each resource bound,
request/result mismatch cases and all outcome branches. A native success fixture and
controlled simulated failure/partial-discovery fixtures are sufficient; do not force OOM.

### Deterministic rendering and export

Renderer version `1` fixes section order and numeric formatting. Preserve warning and raw
sample order, sort unordered category keys, use LF and exactly one trailing newline.
No fresh timestamps or added absolute source paths appear in rendered output. Escape raw HTML,
backticks, pipes and embedded newlines in user-controlled table text. Show units, counts,
existing summaries/checksums, unknowns, hardware failures and the CPU smoke limitation.
Lead with a human-readable outcome, median, and input shape. Use four-significant-digit
summaries in seconds/milliseconds/microseconds/nanoseconds, with a unit legend. Preserve
17-significant-digit raw seconds and checksums in expandable technical details. Static
`details`/`summary` markup is renderer-owned; imported HTML/Markdown remains escaped.
Failed runs show requested counts rather than imply completed calls. JSON remains authoritative.

Implemented command: `hardware-benchmark export INPUT --output OUTPUT`; omit `--output` for
Markdown-only stdout. Also support `python -m hardware_benchmark export ...`. Dispatch
`export` explicitly while retaining current flag-only benchmark invocation and help.
Export exit codes: 0 success, 1 read/validation/write failure, 2 invalid CLI syntax.
Validate/render before creating output; use exclusive creation, never overwrite source or
existing output. Existing benchmark exits remain unchanged. Partial new files on disk
failure remain a documented limitation of the current persistence approach.

M1 acceptance: focused tasks plus full checks, unchanged benchmark output, real saved
JSON-to-Markdown evidence and exact command, no discovery/benchmark calls during export.
No session schema, UI, network or comparison engine belongs in R1.

## Proposed session format

Introduce an explicitly versioned session format; do not reinterpret old schema 1.0 as
a suite. Decide the concrete version and typed schema during implementation, with fixtures.
Use a session manifest and immutable per-attempt JSON artifacts for bounded memory and
incremental progress. Resolve references relative to the session directory, validate IDs
and digests, and reject references that escape the intended artifact root.

Required information groups:

- Session identity, application/source version, requested/resolved plan, lifecycle,
  UTC timestamps, hardware snapshot, and environment observations.
- Case/attempt identity, workload/version, input/model provenance, shape/batch/size,
  requested/storage/compute precision, target/runtime settings, and measurement policy.
- Requested and observed execution placement, verification evidence, mixed/fallback
  details, result status/reason/phase, correctness criteria and observed errors.
- Raw timings, sample/block counts, units, summaries, cache/compile/transfer boundaries,
  memory estimates versus observations, optional telemetry, and interpretation warnings.
- Coverage totals for requested, attempted, successful, unsupported, and other outcomes;
  references to attempt files and interruption information. Never drop unsuccessful cases.

Missing metadata in legacy reports remains unknown; do not invent placement proof,
percentiles, peak memory, or runtime thread counts. Preserve historical files unchanged.
Readers dispatch by explicit schema/version and reject unsupported formats clearly.
Keep import size/depth/sample limits to prevent accidental exhaustion. Export examples
and schema validation rules evolve together. JSON is authoritative; Markdown is derived.

## Durable persistence

For new sessions, publish complete attempt artifacts before making the manifest reference
them. Use an explicitly tested staging/finalization protocol that preserves exclusive
creation and detects collisions; do not assume rename always means no-overwrite or that
atomic rename alone guarantees durability on every filesystem. Bound retries and report
disk-full/permission failures. Interrupted writes remain detectable and recoverable.
Keep the original snapshot and old attempts immutable during resume.

## Comparability policy

Define a comparison signature from workload semantics/version, artifact equivalence,
input identity/shape, precision/quality policy, timed region, transfer/cache policy,
concurrency, and measurement policy. Deliberately varied dimensions such as target/runtime
are comparison axes; disclose them rather than demanding identical targets. All other
conditions must match or be visibly marked as a qualified comparison.

Separate comparisons of identical artifacts from application-equivalent optimized or
quantized artifacts. The latter require explicit quality thresholds and conversion
provenance, and measure software plus hardware. Compare pure-device and mixed execution
separately. Unknown placement or failed validation excludes strict ranking. The W1
contract explicitly permits known legacy NumPy CPU reports for local size comparisons
without relabeling them as runtime-verified device evidence. Do not pool
heterogeneous shapes, backends, or interrupted runs into a misleading average.

Show distributions and raw sample counts. Keep independent sessions distinct from repeated
calls. Speedup needs a named valid baseline and positive denominator; show unavailable
rather than divide by zero or use failed cases. No universal composite score initially.

## Markdown output

Render offline from validated saved JSON. Include session/environment summary, coverage
matrix, per-case status, device/runtime and placement, input/model identity, timing mode,
sample count, median/dispersion, units, correctness, and warnings. Provide report-relative
references to source artifacts. Escape user-controlled names/table content; do not embed
executable HTML. Large sessions use summaries plus detail files, not unbounded tables.
Rendering should be deterministic for the same data and renderer version.

## Milestones and acceptance

- R1 / G1: Read/validate schema 1.0 and render Markdown. Fixtures cover missing/extra/wrong
  fields, non-finite numbers, bad outcome invariants, unknown versions, and legacy warnings.
- R2 / G2 extension beyond M2 minimum: Session/attempt schema, incremental writes, recovery and compatibility fixtures.
  Test disk/worker interruption, collision, malformed references, and coverage totals.
- R3 / G3-G5: Comparison policy and placement/quality-aware summaries. Fixtures prove
  incompatible results stay separated and invalid/skipped cases cannot improve rankings.
- R4 / G6-G7: Stable query/export interfaces shared by presentation and publishing.

R1 is implemented and accepted; the task tree links the session evidence.
R2-R4 remain proposed. Existing exclusive JSON writing and schema 1.0 remain unchanged.

## Dataset-suite evidence and interpretation

Use [canonical vocabulary](../main_design.md#experiment-vocabulary-and-ownership-contract)
and [suite contracts](../experiments/suites_design.md). These requirements apply to future
suite records, not extra mandatory fields in exact legacy schema 1.0 or the W1 manifest.
Future typed schema decisions must preserve recipe/version, suite/scenario, case, participant,
challenge and trial identity, with links to requested/resolved plans and child jobs.

Retain dataset axis meanings, logical/source and prepared shapes, element/nonzero counts,
representations, bytes and transformation identities; workload/model/stopping/quality policy;
requested/effective controls; stage intervals and timing mode; completed work, samples and
partial status. Preserve memory estimates separately from observations and enforcement.
Distinguish numeric correctness, attained quality, execution completion and placement.

H1 summaries say "largest tested size meeting [criterion]" with workload/stage scope, time
budget, repetition acceptance rule and quality/work target. Show adjacent tested failures
and unresolved intervals. Do not claim a global maximum or monotonic capacity boundary from
geometric samples alone. A timeout is censored evidence under the experiment timing policy,
not an exact duration, zero, or successful sample. Never average it with completed latency.

H2 summaries retain scenario makespan, child-job latency, successful completed work and all
failures; equal entry counts do not establish equivalent model computation. H3 summaries
show row/feature ratio and model parameter/work differences. H4 shows sparse representation
and conversions. H5 shows source versus prepared schema and actual computation precision.
Phase durations may overlap; lifecycle wall time is measured directly, not their naive sum.

No hypothesized trend is a required result. Preserve regressions and inconclusive outcomes.
Comparability declares varied axes, held-fixed conditions and uncontrolled confounders;
suite membership or participant display-name equality is insufficient. Persist search
decisions and stop reasons so omitted sizes cannot masquerade as measured limits. Reader,
summary and renderer acceptance fixtures must cover these distinctions when implemented.

## M3 report isolation

The [M3 contract](../../../docs/m3_random_forest_design.md#report-and-command-contract)
defines separate RF plan/trial/manifest/summary format families and stage/quality evidence.
M3-SCHEMA-01 freezes their executable fields and fixtures. Do not broaden R1 or W1 to
accept RF payloads, or require sklearn for saved-report import. Status: implemented and accepted; see the task tree for evidence.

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
New discriminated RF experiment formats preserve strict legacy readers and own trial-level aggregates.
The selection itself was planning-only; later implementation and evidence are linked
from the task queue. Native worker evidence does not close usability review.


### Configurable RF execution slice implemented

CE-PROFILE-01/CE-RUN-01 add strict immutable profiles/plans, shared-pool fresh trials,
versioned evidence and owned source-worker cancellation/recovery. The
[milestone implementation contract](../../../docs/configurable_rf_experiments_design.md#implemented-execution-slice-ce-profile-01--ce-run-01)
owns exact formats and limits. Legacy numerical defaults and validators remain unchanged.
Offline reporting, public commands, desktop controls and packaged workers are
implemented. The task queue links native evidence and remaining visible review gaps.


### Configurable RF offline reporting

CE-REPORT-01 now implements read-only bounded recovery, compatibility groups, trial-level
statistics and JSON/Markdown export. CE-HTML-01 adds standalone SVG/HTML with chart-only
filters; source tests/static chart inspection pass, actual-browser review remains pending.
The [report contract](../../../docs/configurable_rf_experiments_design.md#offline-report-implementation-ce-report-01--ce-html-01)
owns exact schemas, evidence and limitations. Public commands, desktop controls and
packaged workers are implemented; manual GUI/browser review remains open. Existing
defaults and legacy saved-report services are preserved.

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

## Common report contract

Accepted direction, 2026-10-23; existing CPU/RF/CNN schemas retain their meanings.
RF and PyTorch CNN currently use different report paths. A future common validated report
model supplies HTML, Markdown and JSON; renderers must not invent comparison/statistical
policy. This is an obligation, not a frozen new schema or instruction to migrate old files.

Every workload chapter explains question, workload/runtime/target, fixed and varied
conditions, completed work, timing/quality/resources, variation, failure coverage and claim
limits. Stable session/case/trial identities link aggregates to raw observations. Preserve
units, timing boundaries, population IDs/counts, requested/effective settings and unknowns.
Low-quality finite results and incomplete attempts remain visible under declared policies.

Separate matched-workload comparisons, same-task alternative pipelines and broad workload
coverage. Similar metric names do not imply compatible values. A comparison explains
differences and eligibility; absolute RF and CNN training times do not form one score.
Within-workload cross-machine speedups may be shown only with matching declared semantics.

A session overview can link workload chapters and retained evidence. A combined export
does not require one mutable evidence file: preserve incremental artifacts and validated
references. Show invalid/missing evidence without contributing fabricated measurements.
Schema details, cross-session grouping and migration adapters require a selected task.

## Research integration references — 2026-10-25

The [research adoption map](../../../docs/research/adoption-map.md) records evidence and unresolved decisions. RI-01/02/06/07 distinguish retained diagnostic outcomes from proposed quality-qualified comparison, metric boundaries, trial populations and failure coverage. These inputs belong to DESIGN-REPORT-01; existing readers, aggregates and formats keep their current semantics.

## Strategy 3 contract review — 2026-10-26

The [measurement and comparison contract](comparison_contract.md) is the
DESIGN-REPORT-01 review candidate. It owns the detailed metric dictionary, three views,
quality denominators, conservative all-required-slot qualification and compatibility
rules proposed for an additive companion view. Existing summaries retain their meanings;
these decisions are not a schema migration or an implemented quality filter.
