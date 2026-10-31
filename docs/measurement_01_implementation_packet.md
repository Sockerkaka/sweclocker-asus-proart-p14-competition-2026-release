# MEASUREMENT-01: first qualified-report slice

Prepared 2026-10-26. **Reviewable implementation proposal; no code activation.**
Selected recommendation: optional PyTorch CPU CNN revision two. It already records
quality and repeated attempts, so it exposes qualification, partial-evidence and metric
population issues without adding another workload. RF and CPU 1.0 remain untouched.

Authority: [task tree](../agent-design-and-project-goals-documentations/task_tree.md).
Prerequisites: accepted DESIGN-LIFECYCLE-01 and DESIGN-REPORT-01, explicit selection of
this slice, and RELEASE-01 acceptance or a recorded protected-scope exception. The current
request selected the contracts; it does not remove the release gate. DESIGN-SUITE-01 is
needed only for mixed-family execution, not this single-family slice.

## Contracts to implement

- [Lifecycle and persistence](../src/hardware_benchmark/experiments/lifecycle_contract.md).
- [Metric dictionary, quality and comparison](../src/hardware_benchmark/reports/comparison_contract.md).
- [Report wireframes](../src/hardware_benchmark/presentation/report_wireframes.md).
- Existing [CNN recipe](cnn_training_foundation_design.md): data, 50-parameter model,
  SGD settings, 100 epochs and five prediction calls remain unchanged.

The first release adds one optional, separately versioned metadata companion and one
derived qualified view. Names below are proposed wire-format identifiers to freeze at
implementation selection, not formats currently accepted by the application.

## Proposed additive records

### measurement-context-1

Producer-owned per-session metadata collected outside existing timed brackets. New optional
file `measurement-context.json` lives beside the current plan/context. It does not change
context.json, session.json, trial files or their legacy validators.

| Required field group | Exact intended content / validation |
| --- | --- |
| Identity | format, session_id, plan_sha256; both identifiers must match validated existing records |
| Producer | source revision plus changed-source digest when applicable; interpreter version/ABI, runtime/build and collector-policy ID |
| Architecture | physical/OS architecture, process architecture, translation state, probe method per field; unknown allowed with reason, never copied into another field as proof |
| Execution | requested target and requested thread counts; effective thread counts, observed placement and evidence method; observed values nullable when not established |
| Measurement policy | fixed recipe and timing-policy IDs; metric IDs, clock/completion rule, warmup/cache policy; explicit included/excluded boundaries |
| Collection | collection version, scope and overhead timing outside workload brackets; optional fields use not_collected/unavailable with null and reason |

Collector implementation must verify CPU tensor/model residency when asserting observed
CPU model placement, using a narrow typed runtime check outside timing. A CPU build or
requested_device string alone is a declared route, not an independent placement trace.
New process/OS probes need supported platform methods and unknown fallbacks; do not
invent native ARM status from platform.machine(). No driver tuning or extra runtime install.
The schema must enumerate permitted fields/types; no arbitrary dict-of-optional-settings.

If metadata collection fails, preserve execution and legacy evidence. The companion records
unknowns or is absent, and the new strict comparison view explains missing provenance.
Failure to write mandatory raw benchmark evidence follows the existing stop behavior;
companion absence must never silently claim fully qualified comparison.

### qualified-cnn-view-1

Read-only derived output under a new export destination. Required groups:

1. **Source snapshot:** session/plan identity; bounded allowlisted input paths with hashes
   of the exact bytes parsed, file-presence states and producer/version references.
2. **Policy:** `cnn-absolute-quality-1`, `all-required-slots-1`, comparison purpose and
   metric-boundary IDs. No baseline-relative preservation claim from the absolute gate.
3. **Attempts:** unique session+slot keys; original status; normalized lifecycle and evidence
   validity; work counts; quality pass/fail/unknown; per-metric eligibility with every reason;
   exact source references. Missing/invalid rows retain planned slots without invented values.
4. **Case coverage:** planned, completed, valid-evidence, quality pass/fail/unknown,
   eligible counts and contributor IDs, with mechanically checked denominator invariants.
5. **Metrics:** legacy diagnostic population distinguished from qualified attempt population;
   configuration-level qualified status requires all required slots. Values include unit,
   boundary, aggregation method and source trial IDs. Empty population gives null.
6. **Comparison:** comparable/incompatible/unknown/not_requested, policy, changed axes,
   mismatch reasons and affected claim. No ratios for mixed boundaries, changed work,
   missing required provenance or nonpositive denominators.
7. **Limitations:** synthetic-task scope, unmeasured resources, unsupported assertions,
   unresolved persistence and platform constraints. No invisible schema migrations.

A missing companion preserves legacy reading and descriptive metrics. New strict comparison
may be unknown; do not retroactively stamp old records as newly measured. Valid old quality
can still be described when supported by raw observations. Invalid sidecar never invalidates
the user's original files; it invalidates claims that depend on that sidecar.

## Bounded reader and adapter work

Start with existing CNN plans/readers, RF bounded JSON and path checks, and source-local
report services. Reuse strict decoding/finite-value rules where their semantics fit.
RF's manifest/recovery protocol does not fit CNN's marker/checkpoint protocol: use a
small CNN adapter rather than redirecting CNN through RF persistence or a generic registry.

- Read plan/session first. Enforce existing maximum six slots and 8 MiB JSON import limits;
  metadata companion limit 64 KiB, derived view limit 8 MiB as proposed implementation caps.
- Read known filenames only, reject symlink/path escapes, limit arrays/strings/depth and
  validate actual source bytes once. Do not read arbitrary paths from imported metadata.
- Validate committed rows independently where possible, so one invalid trial remains
  visible without hiding valid siblings. A corrupt plan prevents authoritative slot counts.
- Validate metrics newly admitted to the view, including stage_seconds which the current
  summarize path does not comprehensively validate. Never trust arbitrary stage names or
  negative/nonfinite values just because the old record was parsed.
- Bind data identity to validated saved manifests. If array identity is reverified, use
  known shape/dtype/size bounds and allow_pickle=False. Record verification scope; a
  claimed hash without checking the corresponding content is not observed identity.
- Preserve existing CLI/desktop flow; add an explicit qualified-export entry point only
  after its exact name/options are selected. No implicit switch of existing export meaning.
- JSON, Markdown and HTML share one validated view. Desktop integration is a thin caller;
  this slice does not require a combined session or a GUI redesign.

## Acceptance fixtures and tests

Convert the [design scenarios](examples/lifecycle-reporting-scenarios.json) into production
tests when implementation exists; the current fixture checks validate documentation only.

| Area | Required test behavior |
| --- | --- |
| Quality | All pass, mixed fail, all fail, missing/invalid quality; no selection of only passing seeds |
| Population | Five prediction samples -> one trial median; count/ID invariants; no duplicate attempts |
| Timing | NaN/Inf/negative rejection; partial work exclusion; zero denominator prevents ratio |
| Compatibility | Input/model/numerical/boundary/seed/placement mismatch; allowed declared axis; legacy unknowns |
| Persistence | Body without commit, digest mismatch, malformed checkpoint, partial write, missing sidecar; valid siblings preserved |
| Security/bounds | Traversal/symlink/oversized/deep/duplicate-key input rejected without executing anything |
| Separation | Raw files unchanged; legacy summary unchanged; core-only offline export; identical derived outputs for identical snapshot/policy |
| Presentation | Same counts/IDs in all formats; filter never hides failure denominators; explicit unknown explanations |

No speed thresholds. Tests establish contracts, not hardware superiority. Add focused
fault injection at actual seams rather than duplicating the implementation in test code.
Existing tests remain required, including CNN aggregation and RF/CPU regressions.

## Native verification and stop boundary

After focused tests, run strict Pyright, Ruff check/format and full pytest. Perform one
bounded real CPU CNN profile with the qualified runtime, then reopen/export from core-only
environment. Keep source identity, raw output, quality/counts and exact commands. Native
negative/partial behavior must be exercised safely before making recovery guarantees.

If collection changes overhead, use a small paired enabled/disabled run of the unchanged
recipe, alternating order and reporting raw durations/differences without a significance
claim. Collection is outside epoch/prediction brackets; do not subtract estimated cost.
The next EXPLAIN-PILOT-01 adds separately versioned resident/end-to-end measurements only
after this slice, rather than silently broadening it now.

Stop after one complete CNN collection/read/qualification/export slice. Do not consolidate
supervisors, add a shared event bus, implement timeouts, alter training/quality thresholds,
build cross-family sessions, add accelerators or modify CPU/RF schema 1.0. Record newly
observed needs under their existing owner. Full UI/browser acceptance remains separate.
