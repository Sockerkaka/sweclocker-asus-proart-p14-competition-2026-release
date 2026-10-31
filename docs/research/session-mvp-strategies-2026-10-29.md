# Strategic research: smallest unified benchmark session

Research date: 2026-10-29. Status: **analysis and recommendations**, not a new runtime
contract, release acceptance or implementation authorization. The [task tree](../../agent-design-and-project-goals-documentations/task_tree.md)
owns execution status and dependencies; the [unified session packet](../unified_session_design_packet.md)
records the product journey. The owner directs one launch, one running view and one report,
serial workers, continuation of independent work after a failure when safe, and a graceful
stop with an immediate-stop option. Exact schema and operational details below need review.

## Recommendation

Choose **trajectory 2: a fixed-profile RF → CPU CNN vertical slice**. It gives the user one
coherent benchmark and one report, while leaving a clean seam for later profiles. Keep the
already working RF-only experience as a fallback if the combined slice cannot be qualified
before the competition. Do not attempt a generic script language, extra platforms or device
configuration in the first slice.

The smallest credible unit is not a universal framework. It is a small, versioned parent
plan, one parent coordinator, two existing family adapters, a session result referencing
their evidence, and a single renderer for workload-specific sections. The parent is new;
RF/CNN family work and much of the offline summary logic already exist. The unified report,
parent lifecycle, failure isolation and visible integration are not implemented today.

## What exists and what does not

The project has a numerical CPU baseline, scikit-learn random-forest experiments, NumPy
CNN and optional PyTorch CPU CNN; RF/CNN paths have family-specific plans, worker
supervisors and HTML/Markdown/JSON reports. The [source assessment](../../src/hardware_benchmark/main_design.md#current-source-assessment)
and [release packet](../releases/2026-10-25/README.md) are the status/evidence owners.

- RF has a reusable [RFSupervisor](../../src/hardware_benchmark/experiments/rf_supervisor.py)
  and CNN has [TorchCnnSupervisor](../../src/hardware_benchmark/experiments/torch_execution.py).
  Their saved records, failure behavior and recovery rules differ. Neither is a parent
  coordinator for mixed workloads.
- Validated per-family plan constructors already exist in [RF profiles](../../src/hardware_benchmark/experiments/rf_profiles.py)
  and [CNN profiles](../../src/hardware_benchmark/experiments/torch_cnn_profiles.py). Current
  ranges are intentionally bounded; they are not a general profile language.
- Family summaries are available via [RF summary](../../src/hardware_benchmark/reports/rf_experiment_summary.py)
  and [CNN report](../../src/hardware_benchmark/reports/torch_report.py). Their information
  can seed workload-specific adapters. Existing exported family HTML pages cannot simply be
  concatenated into a scalable single report; a new common view and renderer are required.
- The October 25 evidence records 557 tests and packaged runs on the development laptop,
  Windows ARM64 running an AMD64 Python/build. These are historical checks, not fresh
  verification of a new combined session. The owner later inspected reports in Firefox and
  found fragmented UX and report readability problems. Full clean-machine, accessibility,
  Linux/macOS, native ARM64 and GPU/NPU support are not established.
- [Lifecycle source audit](../../src/hardware_benchmark/experiments/lifecycle_contract.md)
  records differing commit markers, stop boundaries and recovery: RF can recover valid
  siblings where a malformed CNN record can reject the full current CNN summary. Existing
  force-stop paths use terminate/wait without a proven bounded reap or orphan policy.

The [older RF→CNN proposal](../../src/hardware_benchmark/experiments/session_composition_contract.md)
is valuable groundwork, but two specifics predate the owner's latest directions: it links
separate chapter reports rather than showing one report containing sections, and it defaults
to stopping after unexpected worker failure. Both must be reconciled in the owning contracts
before implementation. Continue an independent next family after a local failure/crash when
the previous child is confirmed reaped, session storage is usable and its inputs are independent.

## Smallest viable plan and result

### The plan: a frozen snapshot, not a user-script feature

Choose one built-in fixed profile. It names the ordered RF and CNN chapters and resolves
both existing validated family plan snapshots before starting. Its minimum information is:

| Field | Purpose |
| --- | --- |
| Format/version, session ID, profile ID/version | Identify the meaning and this execution without relying on a filename. |
| Ordered entries with stable IDs and family | Explicitly state RF then CNN; this is execution order, not just display sorting. |
| Validated family plan snapshots or bounded references and digests | Preserve actual sizes, trials, recipes, inputs and timing policy; current family plans remain authoritative. |
| Target and thread request; relevant runtime/build identity | Identify the intended CPU route. Effective settings/placement may remain unknown until observed. |
| Continuation, stop and retention policy | Preserve the owner's independent-failure behavior, stop semantics and data/evidence lifetime. |
| Output root and bounded counts | Give the supervisor a writable session-owned location and show planned coverage. |

The fixed profile can initially be code-owned data or a bundled strictly validated file; no
user-facing parser, shell scripting or executable extension loader is needed. The same plan
service should be callable by the GUI and later by a headless entry point. Creating a plan
must not run a workload or perform a download.

### The saved result: one parent view with retained family evidence

Illustrative layout—not an existing format or a promise of exact filenames:

```text
session-<id>/
  plan.json                  frozen parent plan / child plan references
  session-state.json         parent status and child-evidence references
  rf/evidence/...            existing RF plan, trial records and commits
  cnn/evidence/...           existing CNN plan, trial records and commits
  reports/report.html        one session report with RF and CNN sections
  reports/report.md          concise session report
  reports/results.json       validated session results with actual metrics/references
```

The smallest useful parent state/result records session ID and plan identity, ordered entry
IDs/families, raw and interpreted outcomes/reasons, a bounded path to each child evidence
folder, start/finish or unknown, whether a worker exit was confirmed, control requests and
report/export status. Existing child evidence retains individual cases, trial identities,
samples, quality, data provenance and checkpoint details; do not copy or mutate its schemas.
`results.json` should include the actual validated session/section results and identify where
full trial samples and provenance live. It must not be merely a list of report filenames.

For normal completion, persist the frozen plan before work and update durable parent state at
meaningful transitions. Independently validate each child. Derive a common report view from
those snapshots; preserve distinct RF and CNN metric names, units, work, quality and timing
boundaries. Provide one HTML report with both sections, not just links to separate pages.
Opening/rebuilding a report should be read-only and not launch workers or import ML runtimes;
this is an acceptance target for the new path, not a claim that parent export exists today.

Use strict bounded parsing, version checks, path containment and immutable references. The
parent state is a mutable snapshot, not an immutable trial record; define and test its
staged-write/replace and recovery policy against separately committed child evidence.
Filesystem writes may fail and cannot guarantee a durable failure record on an unwritable
disk. After a parent crash, distinguish a durable launch marker from no marker. If a crash
could have occurred after spawn but before its marker was saved, absent evidence is unknown,
not proof that a worker never started. Reopening for reports must be read-only and must not
create recovery artifacts. Do not assert a failure cause without proof.
A hash identifies content; it is not proof against fabricated results.

### Execution and failure boundaries

1. Validate and freeze the plan; create a new, non-overwriting session directory.
2. Start the RF family adapter; record its identity and actual evidence. Reap the worker.
3. A local RF unavailable, invalid-result, workload failure or isolated worker crash is
   recorded; start independent CNN when the previous worker is confirmed dead/reaped, the
   session/evidence root is usable and CNN's prerequisites are independent.
4. Repeat for CNN. One active workload worker does not imply one numerical-library thread;
   requested and observed thread settings are separate.
5. If the user requests stop, stop the whole session. Show a stopping popup and a force-stop
   option while waiting; keep committed results and label active/not-started work honestly.
6. If child liveness cannot be established, shared storage/integrity is unusable, or required
   dependencies are absent, do not start unsafe dependent work. Report the reason and preserve
   what can be read. There is no existing guaranteed force-stop deadline or process-tree recovery.
7. Independently validate available child records and render the session output. A broken CNN
   section must not silently erase valid RF evidence. If writing the report itself fails, keep
   raw evidence and expose the failure where possible.

The owner's desire to continue independent work is broader than “continue only if a dependency
is unavailable.” Never silently change recipes, reduce workload size, switch devices or treat
unstarted work as an actual failed attempt. Preserve actual ordered execution and any display
sorting separately. Python's [subprocess documentation](https://docs.python.org/3/library/subprocess.html)
explains why a timeout and terminating/reaping a child are separate operations.

### Report boundary

The report header says what ran and shows session coverage. Each suite or workload section
owns its applicable question, datasets, metrics, interpretation, meaningful limitations and
evidence links. The session-end summary presents outcomes and references, not one global
research hypothesis or a combined RF/CNN score. Use local graph controls and readable tables,
show independent trials separately from within-trial samples, and do not put long raw JSON
excerpts in the human-facing report. Missing/failed/low-quality results remain visible.

[MLPerf Training](https://mlcommons.org/benchmarks/training/) illustrates why workloads have
specified data and quality targets; this project need not adopt its scoring or claim MLPerf
compliance. [PyTorch benchmark guidance](https://docs.pytorch.org/docs/stable/benchmark_utils.html)
explains warmup, threading, repetitions and synchronization. Optional telemetry can perturb
timing; [PyTorch's profiler tutorial](https://docs.pytorch.org/tutorials/beginner/profiler.html)
explicitly notes profiling overhead. A baseline without optional periodic telemetry and a
separately labeled instrumented run are a reasonable first design, not proof of identical
performance under different thermal/cache conditions.

### Minimum checks before calling the slice a candidate

- RF success → CNN success; one session report has both independent sections and JSON/MD.
- RF local failure/unavailable/crash → prior child reaped → independent CNN actually runs.
- CNN failure/corrupt evidence preserves RF data and shows a scoped CNN failure/unknown.
- Stop while RF or CNN runs; no later launch after user stop; completed evidence preserved.
- Late stop does not overwrite already committed success; not-started entries have no fake trial.
- Unreaped child or unavailable shared storage prevents unsafe further work and is visible.
- One workload unavailable from the start; one-suite run or equivalent partial report shell.
- Reopen/export offline with no model rerun or ML imports; malformed paths and evidence rejected.
- Duplicate start rejected; old family schema/CLI and default evidence remain readable.
- A bounded native Windows run, packaged-candidate test and Project Maintainer's actual GUI/report review
  are distinct from unit/fake-process tests. No untested OS/device claims follow.

## Three strategic trajectories

### 1. Conservative: finish one benchmark as the product

**Scope:** select the existing RF default, repair its reported clarity/UX issues, preserve a
single local GUI-to-report flow, document limits and complete Windows candidate review. Do not
add a mixed-family session, configurable scripting or broader device support. CNN remains
separate future/research work, not silently included in the one-benchmark claim.

**Value:** quickest demonstrable, understandable result with the least new lifecycle code.
**Tradeoff:** a useful baseline but a poor match for the owner's vision of a unified suite
and extending to multiple workloads. No cross-family architecture is proven.
**Earliest credible finish:** one fixed workflow, report and saved evidence reviewed on the
supported Windows configuration; exact release scope and open platform limits explicitly stated.

### 2. Balanced: fixed mixed-workload session with extension seams

**Scope:** the smallest parent plan/results and RF→CNN lifecycle above; one launch, one
running surface, one report shell, graceful/forced stop, continued independent work, saved
artifacts and bounded Windows validation. One bundled profile, no user-edited scripting. Keep
family measurements and raw formats. Design interfaces so a later profile can select more
registered workloads without promising an already-complete framework.

**Value:** directly addresses the user's central complaint and demonstrates how the longer-term
product can grow. **Tradeoff:** needs a new coordinator, a real session report and careful
failure/recovery testing; it cannot promise five models or three operating systems immediately.
**Earliest credible finish:** one repeatable RF/CNN session with accurate partial outcomes,
one report, local evidence, a packaged Windows candidate and human review.

### 3. Broad: profile language, extensions and hardware controls

**Scope:** trajectory 2 plus user-authored versioned declarative profiles, hook/extension
registration, validation and compatibility policies, richer dataset acquisition/retention,
headless workflows, tuning, multi-runtime/device support, detailed telemetry and expanded
report visualizations. Later community collection is another independently gated service.

**Value:** closest to the full open-source platform ambition. **Tradeoff:** a product platform,
not a small feature: extension contracts, schema versions, safety, OS/device matrices,
quality/reproducibility, packaging, support, and maintenance each need real evidence. Plain
Bash/PowerShell scripts can drive commands for technical users but are platform-specific and
are not by themselves a validated cross-platform benchmark language. Untrusted scripts are
executable code; do not run them automatically during preview. Even data-only formats require
schema and resource validation; [PyYAML](https://pyyaml.org/wiki/PyYAMLDocumentation) warns
about unsafe loaders and Python's [JSON documentation](https://docs.python.org/3/library/json.html)
describes permissive default parsing of non-finite numbers and repeated names.

**Earliest credible finish:** user-authored profile works end-to-end for the declared targets,
hooks have explicit contracts and tests, errors/retention are handled and each supported
platform has actual native evidence. Full community upload and prediction are separate projects.

## Time estimates and assumptions

These are **subjective engineering estimates, not measured project velocity or guarantees**.
One focused workday means roughly **4–6 productive hours** of Codex + Project Maintainer collaboration,
including routine review. They assume the existing Windows development laptop, no major
runtime changes, timely user feedback and enough uninterrupted time. They do not assume that
Project Maintainer is available every calendar day. They include the specified validation for each scope;
new hardware, clean-machine access, release-policy decisions, retries and interruptions can
extend calendar time. Ranges are total to each outcome, not additive.

| Trajectory | First coherent demonstration | Scoped Windows candidate with checks | Main uncertainty |
| --- | ---: | ---: | --- |
| 1. One RF benchmark | 1–3 focused days | 3–7 focused days | Report/UX changes and remaining visible review |
| 2. Fixed RF→CNN session | 4–8 focused days | 8–18 focused days | Family adapter/recovery mismatch, report integration and packaging |
| 3. Profile/hook/tuning platform | 15–30 focused days for a limited initial demonstration | 30–70+ focused days for a bounded extensible product | Scope and support matrix; genuine multi-OS/device release can take longer and requires access |

For trajectory 2, rough work chunks are: design/contract decisions 1–2 days; coordinator,
failure and persistence 3–6; common report 2–4; GUI/package/owner verification 2–5.
These chunks overlap and are not independent estimates to add mechanically; uncovered defects
can exceed the range. Re-estimate after the first small coordinator spike and human review.
Trajectory 3's Windows range excludes Linux/macOS and GPU/NPU implementation, native
validation, packaging and support; it is not an estimate of the complete cross-platform vision.

Observed project history provides context, not a calibrated velocity: M1/M2 are dated Oct 18;
RF/M4 Oct 19; RF profile/NumPy CNN Oct 20; PyTorch CNN Oct 22; release evidence Oct 25 and
lifecycle/report design Oct 26. Multiple changes overlap within days, active hours and human
review waiting time are unrecorded, and benchmark runtime is not engineering effort. The
[velocity analysis](../alignment_and_velocity_analysis.md) also does not establish reliable
time savings. Project Maintainer's actual availability is unmeasured; a calendar forecast requires available hours
and tester access. The broad trajectory has no reliable upper bound here for hardware/OS
access, public distribution, a larger workload catalog or community services.

A **demonstration** means the intended journey works for a bounded case with limitations
stated. A **candidate** additionally needs appropriate failure, persistence, packaging,
reproduction and human review. A public multi-platform release needs real platform validation,
licenses, distribution and support decisions; it is not implied by either estimate.

As checked 2026-10-29, [official competition terms](https://projekt.sweclockers.com/asus/villkor)
accept new entries through Nov 30 and editing until voting opens Dec 1; exact final-day hours
were not established here. The project charter suggests Nov 27 as an internal buffer, not an
official deadline. Protect a usable fallback and preserve time for submission/evidence rather
than treating every remaining calendar day as development capacity.

## Maturity and product judgment

This is a substantive **working local CPU prototype with substantial test and evidence work**,
not yet the unified scalable MVP described by the owner. Strengths are real RF/CNN execution,
separate synthetic quality evidence, local reports, worker isolation, documented reproducibility
and honest owner review. Gaps are one session/report, coherent UX, safe multi-family recovery,
clean-machine/native platform evidence and a measured comparison protocol. Existing synthetic
results are useful controlled workload observations, not universal hardware rankings.

The product concept is strongest as an **explainable local ML experiment tool**: readable actual
units, reproducible work, visible failed cases and optional deeper evidence. The risk is
expanding into a plugin platform, all-device profiler, data service and predictor before the
single journey is trusted. A profile system is a sound long-term differentiator, but it should
grow from two or three demonstrated reuse needs rather than an invented universal language.

Recommended order: (1) reconcile the two owner-approved decisions in existing lifecycle,
report and composition owners without accidentally approving other candidate details; (2)
select a small parent plan/evidence packet and bounded implementation task; (3) build and
verify serial RF→CNN and one report; (4) ask Project Maintainer to review it; (5) add validated profile
files or another workload only when that completed path demonstrates what it needs. Retain
trajectory 1 as a viable fallback; do not silently downgrade the long-term product ambition.
