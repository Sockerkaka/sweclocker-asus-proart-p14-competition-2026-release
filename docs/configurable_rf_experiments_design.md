# Configurable experiments with trustworthy comparisons

Status: selected milestone; profile and source execution services implemented 2026-10-20.
Offline reports are implemented; HTML browser review and interface stages remain pending.
Planning task CE-DESIGN-01. The [task queue](../agent-design-and-project-goals-documentations/task_tree.md)
owns activation and evidence. Implements a bounded RF portion of
[US6](../agent-design-and-project-goals-documentations/user-stories/US6_being_able_to_create_custom_benchmarking_profiles.md)
and [US3](../agent-design-and-project-goals-documentations/user-stories/US3_researcher_or_engineer_identifying_bottlenecks.md).
P1 extension; RELEASE-01, SUBMIT-01, VERIFY-01 and outstanding M4 review remain intact.
The existing CNN source-CLI feature is separate; it neither satisfies nor is replaced by this milestone.

## Scope and decisions

First support **a nonempty subset of {1024, 4096, 16384} RF training rows and 1-3
fresh trials per size** (at most nine fits). Keep the entire remaining M3 recipe fixed
and explicit. Reject duplicate sizes; resolve sizes ascending. Execute round-major:
trial 1 at each size, then trial 2 at each size, etc., serially. Record this ordering
policy; it spreads repeats across the session but is not randomized counterbalancing.
No arbitrary sizes, feature counts, model choices, seed editing, precision changes,
thread controls, Cartesian products, scripts, plugins, servers or accelerator execution.

Preserve both defaults: flag-only CLI still runs the existing NumPy CPU baseline;
desktop Start benchmark and compare-rf still run the fixed three-size M3 preset with
one fit per size. Custom experiments are a separate explicit selection, never an overwrite
of the built-in preset. Keep the accepted Tk launcher and self-contained offline HTML.

The small supported size set and three-trial cap reuse already bounded M3 work, without
claiming its historical native results verify the new orchestration. Prefer explicit
typed RF contracts to generalizing the existing CNN plan or adding a generic engine.

## Source inspection: fixed assumptions to address

Inspected at revision private-revision-010; source findings, not new execution evidence.

| Location / symbol | Current assumption and required seam |
| --- | --- |
| datasets/random_forest.py: SIZES, FEATURES, EVALUATION_ROWS, managed_bytes, create_pools | Three sizes; 16384-row master, 2048 evaluation rows, seeds 42/43, 16 features, 16 MiB estimate. Keep recipe/generator; validate selected prefixes and reuse pools across all trials. |
| benchmarks/ml_runtime.py: PARAMETERS, PINS, load_factory | Frozen complete estimator parameters, random_state=314159, n_jobs=1; exact optional-runtime pins. Preserve these; capability checks must use this boundary. |
| benchmarks/random_forest.py: run_trial, structure, metrics | Rows must be in SIZES; case_id=train-N; fixed seeds, 32 trees/depth 8, one fit, one warmup/five predictions. Separate RF case/trial identity from legacy serialization; retain numerical semantics. |
| experiments/rf_comparison.py: compare, no_report | Builds exactly three cases, iterates SIZES once; manifest outcomes keyed by case, not case/trial; creates pools once and saves each trial before proceeding. Add a separate resolved-plan runner using the same workload service. |
| reports/rf_validation.py: recipe, validate_context, validate_trial, validate_plan, validate_manifest | Exact v1 recipe equality, full three-case order, exactly three outcomes, case-ID equality, fixed parameters/seeds/counts and stage/sample checks. Do not relax v1; add distinct RF experiment schemas. |
| reports/rf_summary.py: summarize, render | One outcome per case; grouping key includes context/evaluation/parameters; fixed recipe prose and a single fit value. Add trial rows and across-trial statistics, with explicit compatibility keys. |
| presentation/rf_html.py: render_html/export_html; rf_assets.py: draw | train-N IDs drive size labels/selection; one row per case, fixed five-call labels, one training point and no training variation. Add unique trial identifiers and report-owned aggregates; preserve old renderer. |
| cli.py dispatch; rf_cli.py: rf_main | compare-rf/summarize-rf have no profile inputs; fixed runner and export. New explicit command namespace; leave legacy arguments/exit codes unchanged. |
| desktop/session.py: new_session; controller.py: start/worker_command; worker.py: run_worker | session envelope records only fixed preset; worker calls compare directly and reports all three cases; controller owns one child and cancel markers. Pass a versioned immutable experiment request to the same services. |
| desktop/app.py | Start launches the default directly; no profile editor/import/preview. Add a distinct Custom experiment flow, preserving the current one-click default. |
| desktop/__main__.py; tools/desktop_entry.py; tools/build_desktop.py | Frozen executable is --windowed, exposing only GUI/private --worker; no reliable public stdout CLI. Add a separate console entry/binary and test real packaged routing. Existing build-info hashes and optional-runtime metadata must accompany both. |

Paths above are relative to src/hardware_benchmark except tools/. Existing contract owners:
[M3](m3_random_forest_design.md), [M4A](m4a_report_viewer_design.md),
[M4B](m4b_desktop_design.md), [main design](../src/hardware_benchmark/main_design.md).

## Typed records and identity

Use frozen workload-specific dataclasses internally and exact TypedDict/discriminated
wire records; decode external JSON as object and validate before narrowing. Names here
are implementation targets, not existing APIs.

| Term | Contract |
| --- | --- |
| RFProfile | Reusable user intent, format rf_experiment_profile/version 1.0, display name, ordered requested training_sizes, trials_per_size, and explicit fixed recipe fields. No host paths, outcome, timestamp or executable code. |
| RFResolvedPlan | Immutable validated snapshot of requested profile plus normalized case order, fixed recipe, workload/policy IDs, capability results, estimates, ordered trial slots and semantic hashes. A run adds session UUID, UTC start, source/build/runtime/hardware provenance. Preview has no invented measurements. |
| RFCase | Fully resolved size plus dataset/model/challenge/measurement policy. Case key is SHA256 of canonical semantic fields, not its name; excludes session/trial identity. |
| RFTrialSlot / RFTrialResult | One planned attempt of one case, indexed 1..N, with unique attempt UUID at run creation; exactly one terminal outcome per slot. A retry is a new session/attempt, never overwritten evidence. |
| Timing sample | One measured call within a trial: one fit, five predict_proba calls using that fitted model. The latter are not five independent training trials. |

Profile fixed fields explicitly serialize dataset recipe, features=16, dtype=float32,
layout=C, evaluation_rows=2048, train_seed=42, evaluation_seed=43; model kind and **all**
M3 PARAMETERS; requested_target=cpu; one prediction warmup/five prediction samples;
serial round-major order and the fixed caps. Creation fills every field; import requires
them and checks exact values, not mutable library defaults. New schema fixtures freeze
the current complete parameter list (including null defaults) from the M3 contract.
Name is 1-80 nonblank characters, escaped in reports; no name is treated as a file path.

Canonical semantic JSON: UTF-8, sorted keys, compact separators, finite numbers,
exact normalized field types. Preserve original requested profile snapshot and hash;
resolved semantic hash excludes display name, timestamps, path and participant labels.
Case identity includes size and fixed settings; session/attempt UUIDs remain separate.
Hash equality supports identity checking, not proof of actual execution or comparability.

## Data, lifecycle and measurement

Keep [M3 data and timing definitions](m3_random_forest_design.md) unchanged: one immutable
16384-row train master from PCG64(42) and one immutable 2048-row held-out pool from
PCG64(43) per session, even for a smaller selected subset. This avoids selection-dependent
generation semantics and retains the known memory estimate. Use nested training prefixes;
copy each selected prefix per trial, validate both classes and exact cross-split nonoverlap.
No persistent cache in this milestone. Retain canonical feature/label hashes and generator/
NumPy versions; each trial must match its expected shared dataset identities.

Each trial constructs a fresh forest with random_state=314159, warm_start=False and
the full fixed parameters, then fits once. No training warmup, state reuse or continuation.
These are independent *executions conditioned on fixed data/model seeds*, intended to
show runtime variation; they are not independent datasets or estimates of generalization
uncertainty. Reuse held-out inputs only for evaluation/prediction, never training/tuning.

Retain separate raw generation, preparation, initialization, fit, prediction and evaluation
durations. Shared generation is one session measurement, never duplicated as trial samples.
Preparation times copies; fit includes library-internal conversions/allocations; prediction
includes output allocation. Exclude external checks, callbacks, cancellation polling,
warmup and hashing from measured calls. Evaluate final validated probabilities without
another hidden prediction. Preserve completed stages on subsequent failure. Do not infer
lifecycle duration by adding stages; any future wall measurement needs its own boundary.

Workload remains sklearn_random_forest_classifier:1.0 **only while mathematics and call
boundaries match M3**. New orchestration policy rf-configurable-size-repeat-v1 identifies
selection, ordering and repetition semantics. Workload/timing changes require a new
workload version; profile/schema/renderer versions evolve independently. RF training
builds trees; it has no gradient-descent epochs or learning rate.

## Comparison, statistics and reports

Single-session analysis only initially. Held fixed: workload/data/seed policies, feature
signature, evaluation digest, complete model parameters, timing policy, requested/effective
target and controls, source/build, runtime versions, participant hardware and known thread
context. Training size, prefix hashes/class balance and resulting forest structure are
intentional varied effects. IDs, names and timestamps do not create compatibility groups.
Mismatch yields separate groups with reasons; do not pool incompatible results. Unknown
effective threads/power/thermal/background load stay disclosed, not certified equivalence.

Within each compatible case: retain every fit duration; report successful n/requested N,
mean, median, min, max and sample standard deviation (n-1 denominator; null for n<2).
Within each successful trial: retain five prediction calls and their mean/median/min/max;
across trials summarize **one prediction median per trial**, labelled as such. Never
flatten 15 calls into 15 independent fits. Show per-trial accuracy, baseline and delta;
across-trial quality summaries are descriptive, not confidence intervals. No universal
score, statistical significance, automatic speedup claim or mandatory monotonic trend.
Failed/invalid/cancelled/missing trials contribute no success aggregate; completed partial
stages remain separately inspectable. Valid below-baseline quality stays included with warning.

One report service owns validated rows, compatibility and aggregates. JSON contains all
evidence; deterministic Markdown and self-contained local HTML consume that same model.
HTML shows individual fit dots per size plus clearly labelled summary/spread, trial detail,
prediction samples, quality/baseline, group/size filters and a reset. All six acceptance
outcomes remain in the table regardless of filters. Missing values are not zero. Keyboard
controls, visible labels, no-JS table, escaping/bounded embedding and no network resources
are required. JS handles selection/geometry/unit conversion only, not independent statistics.

## Bounds, capabilities and outcomes

Profile import: at most 64 KiB, existing depth<=32/container/node limits, strict UTF-8,
no duplicates/nonfinite numbers/unknown fields or versions, no bool counts or coercion.
1-3 unique allowed sizes, 1-3 trials per size, at most 9 slots. Retain the fixed 16 MiB
managed-array preflight estimate (master/evaluation + largest prepared copy + scratch),
32 trees/depth<=8 and node bound 16352, five predictions/trial, one child at a time.
Forest/Python/runtime memory remains additional/unknown. Preview shows fits, calls, order,
estimates and no enforced whole-process memory cap or hard deadline. No automatic scaling.
Reports use existing bounded 8 MiB JSON import policy; generated HTML cap stays 16 MiB,
matching presentation/rf_html.py:MAX_HTML_BYTES.

Capability requirement: CPU execution via the currently pinned optional ML runtime,
supported float32 contiguous input, exact estimator parameters and required report/build
metadata. Inventory is not capability proof. create/validate/export work without sklearn;
preview may probe installed versions/importability but never generate data or fit.
Run rechecks capabilities in the actual worker and records requested versus observed values.
No dependency installs, target fallback or pin substitution. A recognizable but unsupported
recipe/target produces an explicit unsupported diagnostic and no measurement; incompatible
schema or malformed input is rejected before creating a runnable session. Missing/incompatible
runtime marks every otherwise valid planned slot unavailable, retaining reasons and reports.

Save plan/all slots before preparation; record attempt start, then immutable trial payload
and digest before starting the next. Terminal statuses: ok, invalid_result, error,
unavailable, unsupported, rejected, cancelled, interrupted, not_run, write_failed.
Every non-ok outcome has phase/reason; absent measurements are null, never fabricated.
Invalid saved references become visible invalid_report rows with no aggregate contribution.
Known numerical/runtime failures retain partial evidence and may continue; cancellation,
write failure and unexpected child crash stop subsequent slots. Unexpected programming
errors retain traceback and fail the session, not an unsupported label.

Shared supervisor for both interfaces: cooperative cancel at phase/trial boundaries;
a running fit may finish before cancellation is observed. Current trial retains completed
phases, remaining slots become not_run. Explicit force-stop terminates only the owned
worker, reaps it, marks the active slot interrupted and leaves other slots not_run. Preserve
earlier immutable trials; reconstruct a bounded report from the plan/start/result records
after child death. Never pretend a killed stage completed. No resume/automatic retries.
CLI Ctrl+C requests cooperative stop; second Ctrl+C explicitly forces stop. Desktop keeps
Cancel/confirmed Stop now. Finalization tries all formats; disk failure may prevent them,
must produce failure status and diagnostics, and must not overwrite earlier evidence.

## Compatibility, storage and interfaces

Keep strict old CPU/W1/RF v1 readers/writers, commands, exports and fixtures. Do not add
optional repetition fields to rf_training_* v1 or reinterpret historical one-trial results.
Introduce rf_experiment_profile, rf_experiment_plan, rf_experiment_trial,
rf_experiment_manifest, rf_experiment_summary, each version 1.0, plus desktop experiment
request envelope version 2.0. Unknown formats/versions fail clearly; no silent migration.
Legacy presentation may adapt validated v1 records in memory as one-trial cases, labelled
legacy and unpooled, but original files are never rewritten. No on-disk converter needed.
Extract reusable workload functions only as required, with golden legacy regressions.

Shared services (planned): profile validate/save/load; RF resolve/preview; supervised run;
offline validate/aggregate/export. CLI and Tk call them; worker receives a validated,
immutable request snapshot rather than a mutable user file path. Editing a profile after
preview invalidates that preview. Run persists and displays the exact selected snapshot;
changed capabilities are reported, never silently substituted.

Profiles default to Path.home()/HardwareBenchmark/Profiles (Windows:
%USERPROFILE%/HardwareBenchmark/Profiles), results to the existing Results sibling.
Allow explicit import/export paths and user-selected result parent. Never write into
the bundle, extraction resources, source package or current directory by accident.
Save As uses exclusive creation; replacing a profile requires explicit user action,
validated atomic replacement, and cannot change an existing run's snapshot. Built-in
presets are read-only. Names do not control paths; handle unavailable home/writable folder
with an actionable path-selection error, not a bundle-directory fallback.

Proposed public syntax (**not available yet**), identical behind python -m hardware_benchmark,
the installed hardware-benchmark entry point and HardwareBenchmarkCLI.exe:

```text
rf-profile create --name "Size repeatability" --sizes 1024 4096 --trials 3 --output PROFILE.json
rf-profile validate PROFILE.json
rf-experiment preview PROFILE.json
rf-experiment run PROFILE.json --output-dir NEW_DIR --host-label LABEL --source-revision REV
rf-experiment export SESSION_DIR --output-dir NEW_DIR
```

Creation emits the full fixed recipe; validation/preview return machine-readable JSON.
Run always resolves/rechecks before allocation (separate preview is optional for scripts);
GUI requires visible preview before Start custom experiment. Run/export write all three
formats and a final stdout JSON status with absolute artifact paths. Progress/diagnostics
go to stderr. New command exit codes: 0 all requested work valid/successful (quality warning
allowed), 1 incomplete/unsupported/runtime/import/storage failure, 2 syntax/invalid profile,
130 user cancellation. Private worker codes are mapped by the supervisor; do not change
legacy public/private exit semantics. Export never imports the ML backend or runs discovery.

Package a separate **console** HardwareBenchmarkCLI.exe beside the existing **windowed**
HardwareBenchmark.exe, from the same revision/environment and shared service sources.
Add a small CLI entry/build target, not a subprocess call to a system Python. Each frozen
entry supports its private worker dispatch; worker_command must select a compatible route
explicitly, not assume every sys.executable is the GUI binary. Preserve freeze_support,
logs, dependency metadata, notices, source hashes, build identity and archive checksums.
Bundled examples are read-only templates copied to user storage. Verify from a separately
extracted folder with spaces/unrelated cwd and no source/Python dependency. Packaging is
an implementation/test deliverable, not a support claim from this design.

## Acceptance gates

Canonical scenario: sizes 1024 and 4096, three trials each, six ordered slots. Save profile,
reload it, preview six fits/30 measured prediction calls, then execute through each interface
using the same services. All six outcomes remain visible, fit variation and per-trial
predictions are inspectable, raw evidence/configuration is reproducible, and built-in
default behavior is unchanged. No equality of elapsed times between interfaces is expected.

| Gate | Required tests/evidence when implemented |
| --- | --- |
| Profile/preview | Round-trip full fields, version/unknown-key/type/size/trial/budget rejection, unique IDs, six-slot order, edit-after-preview protection; no generation/fit during preview; missing runtime diagnostics. |
| Dataset/workload | Shared pool generation once, identical evaluation/prefix hashes across trials, no leakage/mutation, new estimator each fit with fixed parameters/seeds; fake clocks prove phase/poll/check exclusions; legacy recipe fixtures unchanged. |
| Durability | Six outcomes on success, missing runtime, cooperative/forced cancellation, crash and write failure; retained earlier trials, remaining not_run; duplicates/tampered digests/path escape/symlinks/partial files excluded; no overwrite. |
| Comparisons | Known-number fixtures verify sample SD and null n<2, one median/trial, n/N, mismatched groups, no failure-as-zero; low-quality valid trials retained; no-JS/keyboard/filter/table/raw-sample and injection tests for local HTML. |
| CLI/desktop | Same profile -> same semantic plan and report rules; machine stdout/exit codes, writable user storage, default-button/legacy commands/readers unchanged; no numerical work on Tk thread; one child per controller. |
| Packaged milestone | Full project pytest/Pyright/Ruff and relevant JS checks; ML tests actually executed; core-only offline tests; native extracted console preview/run/export and desktop custom/default runs, real cancel/stop and artifact/source hashes. Separate simulated tests, source runs, packaged worker runs and manual GUI/browser review. |

A simulated child or source CLI pass does not satisfy native packaged acceptance. Record
unavailable hosts explicitly; no Linux/macOS/accelerator parity claim is required. If an
extracted build or human GUI review cannot be performed, keep the milestone in review with
that gap; do not mark the entire milestone done. No releases/uploads are authorized here.


## Implemented execution slice (CE-PROFILE-01 / CE-RUN-01)

Completed source services on 2026-10-20; [verification and native evidence](../diary/sessions/2026-10-20-ce-execution-01.md).
At execution-stage completion, reporting and interface stages remained proposed.
The offline report section below records their subsequent source implementation and browser-review gap.
Legacy commands, defaults, RF wire validators and saved reports are unchanged.

`experiments/rf_profiles.py` owns strict loading, exclusive/explicit atomic-replacement
profile saving, frozen RFProfile/RFResolvedPlan/RFTrialSlot values and deterministic preview.
`rf_execution.py` owns evidence validation/persistence, serial execution and bounded recovery;
`rf_supervisor.py` owns one source child, cancel, terminate/reap and finalization.
`rf_worker.py` is private dispatch, not a public command. Frozen dispatch rejects explicitly
until CE-PACKAGE-01. The existing RF numerical service adds optional evidence checkpoints,
outside timers; legacy callers do not use them.

The exact produced v1 formats are frozen by the typed records and strict validators:

| Record | Exact root fields beyond format/version |
| --- | --- |
| rf_experiment_profile | name, training_sizes, trials_per_size, fixed_recipe |
| rf_experiment_plan | profile, profile_sha256, semantic_sha256, slots, capability, estimates |
| rf_experiment_session (private execution envelope) | session_id, created_at, plan_file_sha256, host_label, source_revision, attempts |
| rf_experiment_trial | session_id, plan_sha256, slot, attempt_id, status, phase, reason, legacy_measurement, traceback |
| rf_experiment_manifest | session_id, finished_at, outcomes |

Fixed recipe explicitly contains the complete legacy measurement recipe (including every
estimator parameter), dtype, layout, model, ordering/policy, repetition/slot caps and runtime
pins. Plan slots have index/rows/repetition/case_key. Estimates contain fits, prediction_calls,
warmup_calls, managed_array_bytes/budget and null whole-process memory/timeout limits.
Capability preview records required CPU/runtime settings as not_probed; validation and
resolution do not load sklearn, allocate datasets or fit. Actual runtime probing is in the
worker. Unsupported fixed settings are rejected with the field path and unsupported-value
diagnostic before a session exists; unavailable installed runtime produces all-slot outcomes.

The profile snapshot/hash represents exact JSON configuration, preserving requested order
and name; source file whitespace is not semantic identity. Plans use canonical immutable
strings/tuples and are revalidated before saving. The worker reads only its saved plan once,
checks its file hash against the session envelope, and never rereads the user's profile.
Names are display values, never paths. Profile storage helpers expose the user-home default;
save/import destinations remain explicit for future interface adapters.

Each outcome has index, attempt_id, case_key, status, phase, reason, report, sha256.
Trial evidence embeds an unchanged, strictly validated legacy numerical payload, whose
internal trial UUID remains distinct from the outer planned attempt UUID. Context records
actual source hashes, runtime versions, hardware inventory and provenance; shared datasets
record one generation measurement and prefix/held-out descriptions/hashes. Before each fit,
the worker verifies pool identities against preparation. A changed pool stops further fits.

Plans and all attempt IDs precede worker launch. Start records precede trials. Immutable
checkpoints preserve completed phases and individual predictions, with at most 16 checked
checkpoint names per slot during recovery. Final trials precede digest commit markers and
the next trial. Cooperative cancellation keeps partial measurements; later slots are not_run.
Known numerical failures may continue; unexpected failures retain traceback and stop.
Only an owned process is terminated/reaped. Recovery validates committed evidence, retains
it, and uses separately named recovered records; corrupt evidence gets a visible error.
A partial final manifest is preserved and recovery writes recovery-manifest.json.

No fsync/power-loss guarantee, whole-process memory cap, hard deadline, resume or retries
is claimed. A full disk can prevent final manifests; existing checkpoints/results remain
on disk and the caller receives the filesystem failure. The native pilot's external
120-second watchdog is a test-harness limit, not a service timeout.

Scope clarification: CE-PROFILE-01 freezes formats actually produced in this slice.
The execution stage reserved rf_experiment_summary/1.0 for CE-REPORT-01. Its exact
rows/group/aggregate wire fields, offline compatibility and invalid_report handling are
now defined in the report section below. Execution itself writes JSON evidence;
the offline report service produces Markdown/HTML. GUI/public-command documentation remains later work.


## Offline report implementation (CE-REPORT-01 / CE-HTML-01)

The owner authorized JSON, Markdown and interactive local HTML in one reporting request.
Source implementation is available; [verification evidence](../diary/sessions/2026-10-20-ce-report-01.md)
accepts CE-REPORT-01 and leaves CE-HTML-01 in review for actual-browser checks.
No new public command, GUI flow, packaging or upload was added.

Pure evidence contracts moved from `experiments/rf_execution.py` to
`reports/rf_experiment_evidence.py`; execution re-exports its existing names. This is a
boundary extraction, not a change to numerical execution or legacy RF validators.
`reports/rf_experiment_summary.py` owns bounded offline import, recovery, group identity
and statistics. `presentation/rf_experiment_render.py` consumes that model for all-format
export into a new directory outside the source evidence; it never overwrites an export.
Source evidence is never changed, repaired or resumed by reporting.

### Summary wire contract

`rf_experiment_summary`, version `1.0`, renderer `rf-experiment-report-1.0` has exact
producer fields: format, version, renderer, session_id, question, plan, context, datasets,
varied, limitations, warnings, trials, groups, cases, coverage. The executable TypedDicts
are the field authority. No generic/unversioned result object replaces old formats.

- Each trial row: index, rows, repetition, case_key, attempt_id, status, phase, reason,
  report, sha256, group, included, warnings, measurement. The complete validated numerical
  payload remains inspectable, including raw timing samples, quality, context and identities.
- Each case summary: group, rows, successful_trials, requested_trials, observation_indices,
  prediction_call_count, training_seconds, prediction_trial_medians_seconds, accuracy,
  baseline_accuracy, accuracy_delta.
- Each Statistics record: observations, n, mean, median, minimum, maximum, sample_sd.
  Empty statistics are null; sample_sd is null below two observations and otherwise uses
  n-1. Prediction calls are retained per trial; across-trial summaries use one median per
  trial. Quality differences are percentage points when displayed, not relative changes.
- Groups have id, conditions and reason. Fixed conditions include recorded hardware,
  runtime, source/version identity, recipe, evaluation identity, estimator parameters and
  orchestration policy. Host display labels do not split groups. Different valid fixed
  contexts remain separate; no cross-group or overall aggregate is produced.
- Coverage counts every planned slot by terminal/import status. Only included successful
  trials contribute to case statistics. n/N uses all requested trials at that size as N;
  the exact contributing trial indices are shown. Valid below-baseline quality stays included.

Malformed plan/session identity is fatal because intent cannot safely be reconstructed.
Missing/invalid manifests trigger read-only recovery from known committed slot files,
with a visible diagnostic. Every plan slot remains visible. Invalid digests, unknown fields,
wrong IDs, unsafe references, invalid numerical records and mismatched prepared dataset
identities become invalid_report rows with no aggregate contribution. A started slot with
no committed result is interrupted; absent slots are not_run, with uncertainty explained.
At most 16 known checkpoint names per slot are inspected; partial last checkpoints cannot
turn earlier stages into a successful trial. Validation-only handling of an absent finish
timestamp never inserts an invented timestamp into exported evidence.

### Presentation and remaining review

Markdown and HTML separately explain fits, per-trial prediction calls, quality, observed
spread, recorded context and unknown controls. Single-size/single-trial reports explicitly
say no settings vary; missing evidence is unavailable, never a zero-valued measurement.
All trial rows remain visible regardless of chart controls. Static SVGs show individual
trial points, means and observed min-max ranges; quality uses a fixed 0–100% scale with
majority baselines. Optional hollow dots show prediction calls within trials. Time plots
are zero-based milliseconds. JavaScript only selects groups/sizes and toggles samples;
it does not calculate statistics. A reset restores the initial selection.

The standalone HTML contains no external assets or network requests. Text is escaped,
tables have column headers, native controls have visible labels, and details/tables/static
charts work without JavaScript. The 16 MiB HTML bound remains enforced. DOM-double tests
cover controls and absence of table mutation; they are not a browser/accessibility review.

Three SVG plots from the saved native example were rasterized and visually inspected.
The final example has byte-identical SVGs to those inspected. Browser security policy
blocked file: navigation, so full-page layout, real browser controls, keyboard/screen-reader
behavior and narrow-screen layout are unverified. CE-HTML-01 remains review, with the next
action to open the local example in a normal browser for those checks. CE-CLI-01 is not
activated. No server or alternate browser surface was used to bypass the restriction.


## Implemented source command contract (CE-CLI-01)

The owner subsequently authorized the CLI stage independently of pending HTML browser review.
`rf-profile list` returns fresh built-in profile definitions keyed by `default` and
`repeatability`; `rf-profile export-preset ID --output PATH` saves one without overwriting.
`create`, `validate`, and `rf-experiment preview/run/export` implement the command forms above.
Presets live in a shared RF-specific service, not in CLI-only configuration logic.
Validation and preview return the same fully resolved plan and do not probe ML capability.
Run resolves the profile once, uses RFSupervisor, and exports through the offline renderer.
NEW_DIR contains sibling `evidence/` and `reports/`; regeneration takes `evidence/`
as input and a new destination outside that directory. All outputs are explicit.

Parsed command results use `rf_command_result` version `1.0`, `command`, `status`,
`exit_code`, and operation-specific plan/profile/presets or absolute artifact paths/coverage.
Diagnostics use stderr. Argparse help/errors remain ordinary text, with errors on stderr.
Codes: 0 valid/all successful, 1 incomplete/runtime/storage failure, 2 invalid input,
130 user interruption. Low-quality warnings do not alone fail the command.
First Ctrl+C requests cooperative cancellation, second invokes shared force-stop/reaping;
unexpected adapter errors also reap an owned running child. Existing evidence is retained.
Error responses can leave partial output; they do not promise transactional report writes.

See [source command examples](../command_list.md#custom-profiles-and-scripted-workflows)
and [stage evidence](../diary/sessions/2026-10-20-ce-cli-01.md).
PowerShell six-trial native source execution is verified. Bash, browser interaction,
physical console Ctrl+C, desktop integration and frozen commands are not claimed.


## Source desktop profiles (CE-DESKTOP-01)

The default screen and Start benchmark retain their legacy Controller/worker/results.
Custom profiles opens a separate modal Tk window. Duplicate default copies its supported
RF settings; Load saved / Import reads validated JSON, Save custom creates a UUID-named
file under Path.home()/HardwareBenchmark/Profiles, and Export writes only a new selected
file. Import never rewrites originals; unknown versions/fields and storage failures are
visible errors. Open profile folder opens the per-user location. Return to default closes
the custom window; it never mutates the beginner recipe.

Only name, supported training-size checkboxes (1024/4096/16384) and 1–3 independent trials
are editable. Fixed conditions are visible. Validate and preview shows the exact resolved
plan and trial/sample counts without fitting or probing runtime support. Every edit
invalidates the preview; Run requires the current preview and locks editing until final
outcome. The source window uses the same RFSupervisor and renderer as the public CLI.

New sessions are Results/custom-UUID with request.json (desktop_rf_session version 2.0,
exact fields format/version/plan), evidence/ (unchanged configurable RF formats), reports/
(summary.json/report.md/report.html), and outcome.json (existing desktop outcome shape).
The background controller validates the saved request snapshot, starts the owned RF worker,
polls committed-trial progress and finalizes reports off the Tk event loop. User profiles
are never reread during execution. The request envelope does not change legacy session 1.0.
Unexpected controller failures retain desktop-error.log/desktop-error.json and existing
evidence. Report writes can fail or be partial; terminal UI messages expose this.

Cancel and Stop now signal the shared supervisor through thread events. Termination,
reaping and recovery happen off the UI thread. Completed and unstarted outcomes remain
in the report; no hard memory/deadline guarantee. Duplicate starts are rejected; modal
ownership prevents a default run during custom work, and parent closure requests custom
cancellation before allowing closure. No arbitrary script or advanced framework is added.
Source provenance includes module hashes; source-desktop is a label, not a Git revision claim.

Frozen custom dispatch remains explicitly unsupported until CE-PACKAGE-01. This stage does
not rebuild or change the existing default application bundle. See
[evidence and manual checklist](../diary/sessions/2026-10-20-ce-desktop-01.md).


## Implemented packaging and acceptance (CE-PACKAGE-01 / CE-ACCEPT-01)

This supersedes earlier source-stage statements deferring frozen dispatch. A maintained
tools/portable.spec uses one PyInstaller Analysis/PYZ with windowed HardwareBenchmark.exe
and console HardwareBenchmarkCLI.exe, collecting dependencies once under shared _internal.
The common portable entry chooses the public interface by executable name; retain these
filenames. Both support private --rf-worker dispatch to the same saved-plan service.
Windowed worker diagnostics are persisted without assuming console streams. Default GUI
--worker and existing CLI commands remain unchanged. Build metadata includes source and
packaging hashes, runtime inventory and notices. Presets are package code, exports write
user-selected files, and no editable user profile is stored in the bundle.

Native extracted checks establish default and six-trial custom execution, matching plans,
offline regeneration, errors, child termination/reaping and external user-storage survival
across a fresh replacement extraction. The GUI controller test driver runs in source but
launches the extracted GUI executable for every numerical trial; it does not certify the
packaged visible window. PATH lacks Python and launch cwd is unrelated. Development-machine
execution does not prove clean-machine or cross-platform support. Physical console Ctrl+C,
visible UI/keyboard and browser reopening remain manual acceptance gaps. CE-ACCEPT-01 stays
review; RELEASE-01 remains protected. No CNN changes or publication are authorized.
See [evidence](../diary/sessions/2026-10-21-ce-package-01.md).
