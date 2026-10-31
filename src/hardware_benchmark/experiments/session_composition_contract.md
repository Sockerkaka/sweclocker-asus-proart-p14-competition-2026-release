# Bounded RF-then-CNN session proposal

DESIGN-SUITE-01 preparation, updated 2026-10-30. **Conditional design draft, not fully
accepted or implemented.** Its dependency is acceptance of the
[lifecycle](lifecycle_contract.md) and [report](../reports/comparison_contract.md)
decisions. This preparation does not mark that dependency complete. The
[task tree](../../../agent-design-and-project-goals-documentations/task_tree.md) owns selection.

## Terminology and owner direction — 2026-10-28

The [canonical vocabulary](../main_design.md#experiment-vocabulary-and-ownership-contract)
and [illustrated guide](../../../docs/benchmark_vocabulary.md) define suite, plan, task,
worker and trial. Project Maintainer supports serial-first execution and future supervisor coordination
of dataset lifecycle; this does not accept this whole candidate or change the present RF/CNN
worker-owned data in the sequence below. One worker at a time does not prove one compute
thread. General profile syntax and mixed-family composition remain proposed.

## Purpose and scope

One ordered local session containing one bounded RF chapter followed by one bounded
PyTorch CPU CNN chapter. This answers two workload-specific questions with linked
evidence, not which workload is faster. One chapter may be used alone through existing
workflows; no new generic plugin system, concurrent scheduling or H1-H5 execution is needed.

Keep the existing RF and CNN supervisors as family adapters. The future **session
supervisor** (also called the session coordinator in some plans) is the parent supervisor
for the whole session; it is not an additional required layer above that supervisor. It
coordinates plan/session identity, ordered suite execution, stop policy and evidence
references. Existing family supervisors remain responsible for their specialized worker
operations. Their differing commit markers, recovery rules and work metrics remain
specialized. Similar start/poll method names do not justify consolidating raw persistence.

## Preview and immutable resolution

The future profile contains two validated family profile snapshots and explicit order
`RF, CNN`. Resolve both using their current validators before execution. Reject unknown
fields, arbitrary Python, a changed recipe or unsupported size rather than guessing.
Freeze a session identity, chapter IDs, child plan digests and child slot identities.

Preview must show:

- RF: selected supported sizes, one to three repetitions, at most nine fits; 32-tree
  fixed recipe; five measured prediction calls plus one warmup per fit; fixed seed policy.
- CNN: selected 128/256 sizes, one to three trials per size, at most six trials;
  400/800 updates per complete trial; five prediction calls plus warmup; fresh model/optimizer.
- Total at most fifteen trial slots and seventy-five measured prediction calls. These are
  bounded counts, not runtime estimates or independent datasets. Show each family's counts.
- RF round-major sorted-size order versus CNN round-major input-size order. The chapter
  order is fixed, not randomized; distinguish thermal/order effects from workload differences.
- Optional runtimes needed, data retention, managed-array estimates versus unknown RSS,
  unknown hard timeout and known stop boundaries. Do not promise a finish time.

Editing either profile invalidates the preview. Start consumes that resolved snapshot;
changes require a new plan. Hashes identify content, not evidence of successful execution.

## Ordered execution and resource sequence

1. Create a new parent-owned session folder and immutable plan. Plan/child references
   use allowlisted relative paths; they cannot point outside the root or follow symlinks.
2. Launch RF through its existing adapter in a new owned evidence subdirectory. Generate
   RF data once within that worker; retain current fresh-estimator and per-trial copy rules.
3. Wait for confirmed RF exit and reap. Derive RF evidence read-only, record outcome and
   export availability separately. Do not start CNN while RF process liveness is unknown.
4. Release RF worker RAM through process exit. RF arrays/estimators are not CNN inputs.
   Reusing a seed number is not sharing a data instance. Retain RF evidence and diagnostics.
5. If the outer stop policy permits, launch CNN as a separate owned worker/environment.
   Keep existing master/held-out arrays and fresh per-trial tensor/model/optimizer behavior.
6. Reap CNN, retain its evidence and generated arrays according to the declared policy,
   then generate the one session report with suite sections from saved artifacts when
   evidence and output storage permit. Parent closure records every child slot, including
   chapters never started.

At most one owned child runs. No common RAM cache, model reuse, cross-family pooling or
automatic environment installation. Use the existing verified environments/packaged worker
routes; an unqualified environment combination is unavailable, not an install side effect.

## Outer stop policy, distinct from legacy worker behavior

Owner direction, 2026-10-30: a local unavailable result, execution failure or isolated
worker crash does not by itself prevent a later independent suite from running. Continue
only if the previous child is confirmed exited and reaped, mandatory shared evidence
storage/integrity is usable, and the later suite's prerequisites are independent and valid.
Keep the failure and reason visible. Configuration errors in the resolved parent or child
plan are rejected before children start, rather than treated as runtime failures.

A user stop ends the whole session and prevents later work from starting. First request a
cooperative stop and show the stopping state; an immediate-stop option may terminate the
active worker and lose uncommitted evidence. Preserve committed evidence and label incomplete
work honestly. Do not promise a bounded termination time before it is implemented and tested.
Stop starting work if child liveness is unknown or mandatory shared evidence storage or
integrity is unavailable. Child outcomes must reflect actual evidence; the coordinator does
not pretend that a worker applied the outer policy earlier. No automatic retry or resume.

**Storage failure is not automatically data contamination.** A write failure can prevent
saving, validating or retrieving evidence, while existing independently validated records may
remain usable. Preserve them and display only conclusions supported by intact evidence; do
not automatically mark an earlier successful suite failed. If a shared input or dependency
is missing, corrupt or unverified, every dependent result is invalid or unknown to the extent
that the defect affects it, and dependent work must not proceed. Different RF and CNN data
are not shared merely because they use the same session directory. If failure prevents a
reliable report or durable failure record, surface that limitation through the available
channel; never promise an output could be written to failed storage.

## Ownership and scenario walkthrough

These are desired outcomes to verify in a later implementation, not current behavior. A
fresh report can only be produced when its required inputs and output location are usable.

| Responsibility | Intended owner and boundary |
| --- | --- |
| Session plan, order, status and child lifecycle | Parent session supervisor; one child at a time; confirm exit/reap before next |
| Workload-specific data, model and raw records | Existing family supervisor/worker; retain its own formats and validation |
| Data retention and cleanup decision | Session supervisor coordinates policy; worker physically manages its local resources; no shared dataset manager implied |
| Parent closure and links to child evidence | Session supervisor; preserve existing valid records and mark missing/uncertain evidence |
| Report interpretation and rendering | Report component reads validated saved evidence; opening a report is read-only and does not run models |

| Scenario | Next action and saved/reportable outcome |
| --- | --- |
| Both complete | Record both outcomes and include each suite's own section. |
| RF unavailable, fails or crashes; safely reaped | Preserve its known cause; continue independent CNN if prerequisites and mandatory shared evidence storage are sound. |
| Prior child not confirmed exited/reaped | Stop scheduling; record child status as uncertain where possible, and do not start CNN. |
| Mandatory shared storage/integrity fails | Stop scheduling; retain independently validated evidence; mark affected dependent evidence unavailable or invalid/unknown as supported. A report cannot be promised if required evidence or report destination is inaccessible. |
| Stop requested during CNN | Do not start later work; request cooperative stop, permit immediate stop while relevant, and retain committed RF/CNN evidence; distinguish active incomplete work from unstarted slots. |
| Missing/corrupt child evidence or failed report export | Preserve original files; surface the reason and do not infer success. If report generation is still possible, show unavailable results and any valid independent suite sections. |

## Partial evidence, retention and reopening

Parent owns references/closure; child owns its evidence format. Never flatten or rewrite
both children into one mutable result. A parent overview can be rebuilt from a valid
parent plan and validated child snapshots without importing either ML runtime.

Missing chapter directory means not_run only when the parent plan exists and no child
start evidence establishes execution. A missing final parent overview does not erase
child commits. Invalid child evidence stays visible and blocks that chapter's comparison.
Opening a saved session does not create recovery manifests or start workers.

Default disk policy: retain plans, outcomes, checkpoints, logs, source/context metadata
and CNN generated arrays that the existing workflow stores. No silent cleanup is added.
Any later cleanup is opt-in, limited to recorded benchmark-owned resources, after child
reap; retain content digests and record which payloads are no longer available. User files
are never deleted. A second local copy is not an independent backup guarantee.

## Reports and implementation boundaries

One report contains a section per planned suite, with that suite’s own metrics, questions,
quality rules and caveats. A failed, interrupted or unstarted section shows the supported
status and a concise known reason; unknown cause remains unknown. A completed suite can
still show its validated results. A simple session status and section index may describe
coverage without creating cross-suite analysis. The MVP has no cross-workload summary,
composite score, combined graph or automated bottleneck conclusion. It does not generate
conclusions from failed or missing work. Any future cross-suite analysis or script-driven
summary is separately designed and must define comparability and missing-data rules.
Full session wall time, if later collected, must be directly measured and labelled with
included setup/export work. Shared display structure consumes report-owned calculations.

Implement only after lifecycle/report review, separate suite selection and release gate.
The first single-family [MEASUREMENT-01 packet](../../../docs/measurement_01_implementation_packet.md)
does not need this composition engine. A future suite packet must include parent death,
RF completion/CNN unavailability, mid-CNN cancellation, failed export, hash mismatch,
unreaped child and offline reopen cases. Visible review follows implemented UI, not this draft.
