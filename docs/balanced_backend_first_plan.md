# Balanced MVP: backend-first strategy and milestone plan

Date: 2026-10-29. Status: **planning proposal**, requested by Project Maintainer. This document
organizes the balanced trajectory around backend, reports and GUI. The approximate
70/20/10 split is a planning and detail emphasis, not measured effort, a staffing
promise or a reason to skip necessary cross-cutting verification. Actual effort will be
re-estimated after the first implementation slice.

**Status update, 2026-10-30:** The owner-directed B0 scenario decisions and B1.1
identity inventory were recorded in the [session candidate](../src/hardware_benchmark/experiments/session_composition_contract.md)
and [baseline](b1_1_baseline_2026-10-30.md). B1 work still to be done and implementation
are separate from the requested [spring cleaning](spring_cleaning_plan_2026-10-30.md);
the [cleanup batches](spring_cleaning_execution_2026-10-30.md) are recorded.
The milestones below remain a proposal; the task tree owns the current selection.

The [task tree](../agent-design-and-project-goals-documentations/task_tree.md) remains
the **only execution queue**. B0–B7, REPORT-A–C and GUI-A–C below are local planning labels,
not new active task IDs or completion claims. Map each selected slice to existing or
explicitly added task-tree packets before starting. This request authorizes research and
planning only: no runtime behavior, existing schema, release gate or task status changes.
The current queue protects RELEASE-01; implementation must either satisfy its gate or
have an explicit protected-scope decision documented when work is actually selected.

## 1. Target, starting point and scope

**Target journey:** open application → built-in fixed profile is ready → Run benchmark →
one supervised session runs RF then CNN → one HTML report, concise Markdown and a
machine-readable JSON result, with each workload's evidence retained. A future headless
entry point and profile language can call the same session service.

**Backend first:** build and verify the plan, supervision, measurements and saved evidence
without depending on a new GUI. Create minimal structured outputs and a developer/test
entry point early so correctness can be reviewed. Design the report data contract early;
postpone polished presentation until meaningful saved measurements exist. The GUI becomes
a thin final consumer of the same service. Basic end-to-end, stop and owner checks remain
mandatory even if they take more than 10% of actual effort.

**Current evidence:** the [source assessment](../src/hardware_benchmark/main_design.md#current-source-assessment)
records CPU RF and PyTorch CNN family workflows, family-specific workers and reports;
no common mixed-family session/report is implemented. The [October 25 release evidence](releases/2026-10-25/README.md)
records 557 tests and package runs on the development laptop (Windows ARM64 host, AMD64
runtime); these are historical, not evidence for the future parent session. Project Maintainer has since
reviewed both reports and documented [specific usability issues](releases/2026-10-25/human-release-review.md).
Linux/macOS, native ARM64, GPU/NPU and a separate clean machine remain unverified.

**MVP includes:** fixed built-in profile, one active workload child at a time, RF and CNN
with their existing input recipes, separate per-family quality and measurement semantics,
independent-failure continuation where safe, one report structure, truthful partial outcomes,
minimal Windows UI and actual verification. One worker does not establish one compute thread.

**Defer:** general user-authored scripting/hooks and editor, custom profile menus, user
hardware tuning, external dataset downloads, shared cross-family data cache, parallel workers,
new accelerator backends, three-OS packaging, 3D plots, upload/aggregation/predictor and a
new GUI toolkit. A new model, larger dataset or new measurement recipe is a separately scoped
follow-up, not an implicit requirement for this MVP. Protect the existing RF-only fallback.

## 2. Why the backend deserves the initial focus

A benchmark needs a stated question, fixed and varied conditions, a known amount of work,
meaningful timing boundaries, data/quality rules, repeated observations and visible missing
results. The existing RF and CNN already do **real bounded ML training and prediction on
synthetic tasks**; their scope is simply too narrow to claim general ML or image performance.
Improving the protocol can make them more useful without changing recipes for appearance.

The current implementations are materially different:

| | Random forest | PyTorch CPU CNN |
| --- | --- | --- |
| Data | Synthetic tabular data; 16 features; training rows such as 1,024 and 4,096 | Labeled synthetic line images, 1×16×16; 128 or 256 **training images** |
| Work | Fresh 32-tree fit per trial, then held-out prediction | Fresh model/optimizer, 100 fixed epochs; 400 updates at 128 images or 800 at 256 |
| Prediction | Five timed calls within each fitted-model trial on a held-out batch | Five timed calls within each trained-model trial |
| Quality | Held-out performance and majority baseline, subject to its contract | Finite/loss/held-out observations and the existing recipe's quality rules |
| Timing | RF fit and bulk prediction have specified boundaries | Summed epoch timing and training-wall timing have different boundaries |

These counts and bounds are source-described in the [RF milestone contract](configurable_rf_experiments_design.md),
[CNN plan](../src/hardware_benchmark/experiments/torch_cnn_profiles.py),
[CNN design](cnn_training_foundation_design.md) and
[metric dictionary candidate](../src/hardware_benchmark/reports/comparison_contract.md).
Five prediction calls are samples within a trial, not five independent fits. RF prediction
is time for the specified held-out batch, not one-row latency. CNN 128 versus 256 changes
training-example count and updates, not image dimensions or equal total work. Do not compare
RF fit time directly to CNN epoch-loop time or call either difference a hardware speedup.

A meaningful fixed-work test and time to a quality target answer different questions.
[MLPerf Training](https://mlcommons.org/benchmarks/training/) explicitly defines datasets
and quality targets for its time-to-quality benchmarks; do not copy its scoring, outlier
rules or claim compliance. Scikit-learn distinguishes bulk and atomic prediction scenarios
in its [computational performance guidance](https://scikit-learn.org/stable/computing/computational_performance.html).

## 3. Phase 1 — backend and benchmark evidence (main planning focus)

### B0. Reconcile decisions and select the implementation packet

**Purpose:** make the owner-directed journey and safety behavior unambiguous before code.

- Review [lifecycle](../src/hardware_benchmark/experiments/lifecycle_contract.md),
  [comparison](../src/hardware_benchmark/reports/comparison_contract.md) and
  [RF→CNN composition](../src/hardware_benchmark/experiments/session_composition_contract.md)
  candidates alongside [the unified UX packet](unified_session_design_packet.md).
- Reconcile two older proposal conflicts: the owner requests one report **containing** suite
  sections, and later independent work should continue after a local failure/crash when the
  prior child is confirmed reaped, evidence storage works and the next inputs are independent.
- Record one Stop action → stopping popup → immediate-stop option. Graceful and forced stop
  have different effects; do not imply a bounded termination guarantee that is not tested.
- Record the release/selected-scope decision, exact scope, owners and task IDs in the task
  tree. Accept only the decisions actually agreed; keep unrelated candidates in review.

**Done when:** a short contract/decision record maps owner decisions to failure, stop,
report and evidence behavior; existing formats and legacy CLI are explicitly preserved.
No executable result is claimed by this design-only milestone.

### B1. Freeze baseline and define the first experiment

**Purpose:** know precisely what is already measured before changing it.

- Identify source revision **plus any dirty diff**, interpreter/dependencies, package identity,
  CPU host and process architecture, and current default family plan/dataset identities.
- Build a field-to-source metric dictionary: name, unit, timed start/end, amount of work,
  warmup, sample/trial population, data split, quality and missingness. Separate observed
  effective settings from requests and unknowns.
- Define one RF question about the declared training-row cases and one CNN question about
  training-image counts. Keep fixed-work outcomes separate from learning-quality claims.
- Record current behavior as the baseline. Do not change workload/schema 1.0, old family
  formats, seed policies or timers merely to fit a new parent. A proposed meaningful change
  gets a new versioned workload/measurement policy and a separately selected packet.

**Done when:** RF/CNN metrics and work counts can be reconstructed from the existing plans
and records, and a reviewer can say exactly which comparisons the initial profile supports.
Prior historical evidence is linked; it is not relabeled as a new measurement.

### B2. Resolve one fixed plan

**Purpose:** transform one built-in RF→CNN definition into an explicit, reviewable session.

- Reuse [RF plan validation](../src/hardware_benchmark/experiments/rf_profiles.py) and
  [CNN plan validation](../src/hardware_benchmark/experiments/torch_cnn_profiles.py).
- Persist a versioned parent identity; ordered family entries; exact child plan snapshots
  or validated, bounded references/digests; declared CPU/thread request; planned slots;
  stop/continuation and data-retention policies; measurement policy; output identity.
- Validate limits and dependencies without doing ML work, downloading data, executing
  arbitrary scripts or silently changing settings. Show the intended fixed order.
- The built-in profile can initially be code-owned data or a bundled validated file. No
  public profile language, plugin registry or user-facing setting editor is required.

**Done when:** the same input resolves to the intended bounded plan; malformed or incompatible parent/child plan is rejected before any child starts,
changing intent produces a new plan, and the child plans retain their
existing semantic identities. A test/CLI entry point may run the service without a GUI.

### B3. Coordinate one worker at a time

**Purpose:** run the existing RF and CNN workers as independent parts of one session.

- Create one parent session directory. Start RF using [RFSupervisor](../src/hardware_benchmark/experiments/rf_supervisor.py),
  then CNN through [TorchCnnSupervisor](../src/hardware_benchmark/experiments/torch_execution.py).
  Family-specific data preparation and raw evidence remain with current workers initially.
- Track planned, active and completed work without treating process exit code as trial
  success. Confirm the child exited and was reaped before launching another.
- Continue an independent next workload after a local unavailable result, runtime capability or quality failure
  of that already-valid planned workload, ordinary error or isolated worker crash if the prior child is reaped,
  storage is usable and the next work's prerequisites are independent. Preserve the reason.
- Stop the whole session on user request, unconfirmed child liveness or unusable shared
  session storage/integrity. Dependent work remains unstarted/blocked, not a fake failed trial.
- Guard against duplicate starts. One active workload worker and the compute-thread count
  remain separate. Record requested and effective thread policy or unknown.

**Done when:** integration tests demonstrate RF failure/unavailability followed by actual
CNN launch when safe, and demonstrate no next launch when the prior child cannot be confirmed
reaped or shared storage is unusable. One bounded real local run verifies the actual route.

### B4. Stop, save and reconstruct evidence

**Purpose:** make partial and completed work useful even when the session does not finish.

- Save the resolved parent plan before work. Maintain bounded parent state and references to
  family-owned trial/checkpoint/commit records; do not force RF and CNN into one raw schema.
- Request cooperative cancellation of the whole session; allow a separate force request.
  Preserve committed successes even if a stop arrives late. Never start later work after a
  user stop. Do not promise instant cancel or a hard deadline absent tested implementation.
- Distinguish launch requested, launch confirmed, worker exited/reaped and durable outcome.
  A parent crash between spawn and recording a marker leaves absence **unknown**, not
  automatically “never started.” Define and test staged writes/replacement under Windows.
- If evidence cannot be written, show a storage failure where possible; do not guarantee a
  durable failure record on a full/unwritable disk. Keep previously committed siblings.
- Offline reopening must use read-only evidence readers, not RF supervisor recovery routines
  that can write files. Current CNN summary may reject a corrupted record globally; contain
  that failure and keep valid RF evidence visible without inventing CNN trial outcomes.
- Clean only app-owned temporary resources after the last consumer and confirmed exit;
  deletion of stored dataset/cache payloads follows explicit retention policy. User files and
  unrelated caches are never deleted. Do not claim RAM returned immediately after object release.

**Done when:** user-stop/force, late-stop, corrupt CNN, partial RF, unknown liveness and
unwritable storage cases are exercised with honest, independently verifiable outcomes.
Python documents that subprocess timeouts and termination/reaping are different operations;
[Python subprocess guidance](https://docs.python.org/3/library/subprocess.html) supports this
boundary. Native Windows stop/reap evidence is separate from fake-process unit tests.

### B5. Make measurement policies credible

**Purpose:** move from “it ran” to “the result answers a clear bounded question.”

1. **Timing:** define preparation, model setup, training, prediction and evaluation boundaries
   from the actual code. CNN summed epoch durations and training-wall duration are distinct;
   wall time may include checkpoint/validation work between epochs. Do not subtract them and
   label the remainder as hardware-only overhead. Measure end-to-end session time directly
   if needed; do not sum overlapping or differently scoped stages.
2. **Work and quality:** save examples, updates/epochs, input shape/dtype, model/config,
   prediction batch size, quality and outcome counts. A 100-epoch CNN run at 256 images has
   twice the updates of 128; that is a scaling question with changed work, not equal-work
   speedup. Retain low-quality/failed trials with a separate comparison-eligibility field;
   do not cherry-pick passing seeds or retroactively change old aggregates.
3. **Data validity:** retain generator/version, seeds and actual data digests where available;
   training and held-out splits stay separate. Seeds alone do not promise identical bytes
   across library versions. No repeated tuning on the fixed held-out evaluation set. See
   [scikit-learn's leakage guidance](https://scikit-learn.org/stable/common_pitfalls.html).
4. **Sampling:** keep warmups separate, retain raw samples in order, distinguish repeated
   fresh trials from calls within a trial and identify n/N. Mean/standard deviation require
   a named population; sample SD is unavailable for n<2. Three trials support a descriptive
   pilot, not robust tail percentiles or a claim about independent machines. Use a separate
   pilot before choosing any new thresholds or policies; no fragile speed assertion in tests.
5. **Conditions and order:** preserve declared RF→CNN order, requested/observed threads,
   runtime/build versions, OS/process architecture and known power/thermal/background
   conditions where available. Unknown remains unknown. NIST explains why fixed monotonic
   order can confound drift with the varied input: [run-order guidance](https://itl.nist.gov/div898/handbook/pmd/section4/pmd443.htm).
   An explicit future counterbalanced or repeated-session study may investigate order effects;
   do not silently reorder the default session or infer causality from a trend.
6. **Instrumentation:** timing/outcome/provenance are mandatory. Optional periodic telemetry
   is off in the initial comparable baseline unless a selected profile explicitly requests
   it; record actual availability, provider, units, interval and scope. Profiler/telemetry
   overhead requires a separate declared comparison; temperature alone does not prove
   throttling. [PyTorch's profiler tutorial](https://docs.pytorch.org/tutorials/beginner/profiler.html)
   notes profiling overhead. Do not automatically change OS power, affinity or priority.
7. **Repetition:** later repeat across separate sessions/days or devices to investigate longer
   variation; within-session calls cannot establish day-to-day or cross-machine reproducibility.
   [NIST measurement variability](https://itl.nist.gov/div898/handbook/mpc/section1/mpc114.htm)
   distinguishes short- and long-term variability.

**Done when:** each reported metric has a verifiable source/definition, explicit work and
quality rules, and compatible comparisons are separated from diagnostics. Old outputs remain
readable and no new benchmark methodology is claimed before it is implemented and measured.

### B6. Run a bounded pilot, then select evidence-led improvements

**Purpose:** gather quantitative and qualitative material for the report without changing
multiple variables at once.

- First run a small one-size/one-trial-per-family plumbing check. It establishes the journey,
  not a statistical comparison.
- If budgets and existing family validators permit, run the existing bounded two-size,
  three-trial-per-size RF and CNN profile: **6 RF + 6 CNN planned trial slots**; up to 12 attempts if all start and no retries occur.
  Each successful trial has five prediction samples, at most **60 within-trial calls** if
  all complete. Unstarted slots are not fabricated attempts.
  RF sizes are training rows; CNN sizes are training-image counts. Preserve the actual plan,
  order, every failure, quality and sample count. These are not 12 independent machines.
- Repeat the whole session only if useful and authorized within resource/time budgets. A
  separate-session or another-day repeat can expose drift but cannot prove portability.
- Inspect whether the current figures genuinely answer the declared questions. If a metric
  is too small/noisy, design one narrow, versioned change with a pilot and protected legacy
  outputs. Candidates include better labeled batch prediction or a separately timed lifecycle;
  do not add a model, data download or measurement just to increase a count.
- Record revision/diff, environment, exact plan and commands, requested/effective settings,
  generator/hash, result paths, errors and limitations. No pass/fail speed threshold.

**Done when:** an actual saved session supplies traceable data and coverage for report work,
with both successes and failures honestly recorded. A pilot does not establish a universal
performance claim or force an expanded workload design.

### B7. Verify and hand off backend contract

**Purpose:** establish a stable boundary that report and GUI layers can consume.

- Meaningful tests: independent RF failure/crash after confirmed reap → CNN starts;
  unreaped child/shared-storage failure → no unsafe next launch; stop → no later launch;
  late stop → committed results preserved; parent crash marker gap → unknown; corrupt CNN →
  RF retained; malformed/escaped paths rejected; duplicate start rejected; offline read
  without ML runtimes or benchmark execution; old formats and CLI remain valid.
- For changed Python: focused tests, Pyright, Ruff; at the selected milestone run full
  `pytest`, Pyright, Ruff lint and format plus a bounded native demo under repository rules.
  Distinguish fake-process/unit tests, source native runs, package runs and owner review.
- Define immutable plan, mutable parent status/commit policy, validated per-family references,
  execution outcomes, work/metrics/units/quality, and report-ready view. This is an API/data
  contract for the application, not a public plugin promise or general profile language.

**Done when:** the selected backend path and its failure cases have evidence at the promised
scope, and Phase 2 can consume saved records without launching ML. Any untested OS/device,
parent-death/process-tree behavior or hard deadline is listed as unknown, not guaranteed.

**Dependencies:** B0 → B1 → B2. B3 and B5 can be designed with B2 but B3 implementation
uses the resolved plan. B4 builds on B2/B3 and informs persistence fields. B6 follows a
working B3/B4 path and B5 policy. B7 follows the selected backend slice and pilot. Minimal
report views/fixtures cross these milestones; no visual polish is required to check them.

## 4. Phase 2 — reports and results (secondary focus)

### REPORT-A. Common validated session view

Consume B2/B4/B7 records through workload-specific adapters. Preserve family formats,
quality semantics, actual work and metric units. One section per selected suite/workload;
include unavailable, failed, partial, low-quality and not-run work with coverage counts.
A common session ID/header is not a universal numerical schema or score. A malfunction in
CNN report extraction must not silently hide valid RF evidence. JSON exposes actual validated
results and references to raw samples; it is not just a list of filenames.

### REPORT-B. One report, three outputs

Generate one offline HTML page with neutral session overview and repeated suite sections.
Place each suite's question, interpretation, data/method and limitations near its results;
end with session-wide provenance and links. Use graph-specific controls when useful, clear
units/counts, accessible text/tables and scalable bounded lists. Group sizes for display
without rewriting chronological execution order. Do not paste raw JSON into the human
page; keep the JSON artifact separately. Produce concise Markdown from the same validated
view. Escape user/profile text and do not run models while exporting/reopening.

### REPORT-C. Human review and correction

Use B6 real data and controlled partial/corrupt fixtures; keep their provenance separate.
Project Maintainer checks what was run, graph/data clarity, status, keyboard/resize and report navigation.
Fix specific findings. Initial browser/report review does not certify all accessibility or
other operating systems. Existing individual family reports remain valid and reopenable.

**Phase 2 exit:** a report regenerated offline from saved evidence and reviewed by Project Maintainer,
with one complete and one incomplete scenario, no fabricated metric or cross-family score.
A lean read-only report-data interface must already exist during Phase 1.

## 5. Phase 3 — GUI integration (initial 10% focus)

### GUI-A. Single launch

Use the existing accepted Tk + offline HTML architecture unless a separate, evidenced
interface decision changes it. Show a concise built-in default profile summary and one
**Run benchmark** action. Avoid building editors, tuning controls or extra configuration
windows. The frontend calls the same session service tested in Phase 1; it must not own
another benchmark engine. Keep previous workflows/fallback accessible until migration is
explicitly selected and verified.

### GUI-B. One running view and stop popup

Show current workload/case/stage and actual coverage where known. One **Stop benchmark**
action requests cooperative stop; a stopping popup offers **Stop immediately** while
waiting and explains loss of the active stage. Do not represent a request as acknowledgement
or promise completion before confirmed exit. Present unavailable telemetry as unknown/absent.

### GUI-C. Open results and acceptance

Show a truthful final session outcome, **Open report** and **Open results folder**. Ensure
controls remain usable at smaller window sizes and via keyboard. Rebuild a private Windows
candidate, test its worker route and ask Project Maintainer to perform the visible journey. A package
worker test is not the same as human GUI acceptance. Browser/report, safe stopping and
partial outcomes are release requirements even if GUI effort exceeds the 10% planning goal.

**Phase 3 exit:** Project Maintainer can perform the single end-to-end journey and understands the report,
with independent failures and stop behavior shown honestly. No release/publication or
cross-platform support follows automatically.

## 6. Timeline, dependencies and decision points

The earlier [strategy study](research/session-mvp-strategies-2026-10-29.md) estimated the
bounded combined trajectory at 8–18 focused 4–6-hour days for a checked Windows candidate.
The more detailed calibration/evidence work requested here may add roughly 2–6 focused days
if it requires new measurement behavior: a provisional **10–24 focused-day range** for this
expanded scope, with overlap and large uncertainty. The 2–6 is not a measured historical
rate, and baseline documentation/reuse could reduce it. A first plumbing demo may arrive
earlier. Broad new models, large downloads, GUI redesign, Linux/macOS, accelerator support,
external tester delays and public services are outside the estimate.

| Order | Work | Gate before advancing |
| --- | --- | --- |
| First | B0–B2: decisions, source/measurement baseline, frozen plan | Decisions are traceable; selected task and release/exception boundary explicit |
| Next | B3/B4: serial coordinator, stopping and durable family references | Safe failure/stop/reap behavior demonstrated at stated scope |
| In parallel with later backend | B5: measurement dictionary and quality rules | Report semantics and planned comparison eligibility agreed |
| Then | B6/B7: bounded pilot and backend handoff | Actual records and meaningful failure tests available |
| Next | REPORT-A–REPORT-C: unified validated report | Offline regeneration and owner report review |
| Last | GUI-A–GUI-C: thin GUI and packaged candidate | End-to-end user review, appropriate full checks and documented limits |

A “day” means 4–6 productive collaboration hours; it is not one calendar day. Earlier
milestones overlap on recorded dates and active hours are unknown. Re-estimate after B0/B1
and the first coordinator slice. The [official terms](https://projekt.sweclockers.com/asus/villkor)
say new competition entries run through 30 November; keep time for submission preparation
and preserve the existing RF-only fallback. Do not treat an estimate as a promise.

## 7. Working agreement and next action

Codex maintains code, tests, evidence and a short progress update for each selected task:
what changed, what was actually tested, what remains uncertain and next ready task. Project Maintainer
reviews user-visible outcomes and makes product/scope decisions; no computer-use inspection
or control occurs without the previously requested explicit permission. New discoveries
are classified and linked to the owning contract, not automatically expanded into the MVP.

**Originally proposed first task:** B0/B1, a bounded review of the existing lifecycle/report/session
contracts and RF/CNN metric dictionary. Resolve the owner's independent-failure and stop
choices and distinguish existing evidence from new requirements; then define one selected
parent-plan implementation packet. Do not start that implementation or weaken RELEASE-01
because this strategy document exists.
