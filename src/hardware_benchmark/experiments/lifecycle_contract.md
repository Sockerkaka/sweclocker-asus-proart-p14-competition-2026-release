# RF and CPU CNN lifecycle contract

DESIGN-LIFECYCLE-01, 2026-10-26. **Design candidate for review; not implemented.**
Source audit: `private-revision-017`. The
[experiment design](experiments_design.md) owns this contract; the
[task tree](../../../agent-design-and-project-goals-documentations/task_tree.md) owns acceptance.
Terminology follows [main design](../main_design.md#experiment-vocabulary-and-ownership-contract).
Do not change CPU schema/workload 1.0 or reinterpret existing RF/CNN records.

## Owner direction and review boundary — 2026-10-28

The [canonical vocabulary](../main_design.md#experiment-vocabulary-and-ownership-contract)
and [illustrated guide](../../../docs/benchmark_vocabulary.md) distinguish workload, task,
worker, stage, trial, suite and plan. The owner selected serial first: at most one active
workload worker, with compute-thread policy requested and observed separately. A future
session supervisor coordinates dataset lifecycle and can delegate preparation; it must
track artifact identity, consumers, retention and cleanup. Current resource ownership in
section 4 remains unchanged. This accepts these direction principles only, not every state,
persistence or cancellation detail of this review candidate.

## Session boundary update — 2026-10-30

The parent **session supervisor**, also called session coordinator, is the same proposed
role. Owner-directed continuation, stop and storage-failure scenarios are recorded in the
[session composition contract](session_composition_contract.md#outer-stop-policy-distinct-from-legacy-worker-behavior).
They do not claim current family supervisors already provide those guarantees.

## 1. What the code actually does

This table describes source behavior, not freshly verified native guarantees. References:
[RF supervisor](rf_supervisor.py), [RF execution](rf_execution.py),
[CNN execution](torch_execution.py), [RF workload](../benchmarks/random_forest.py),
[CNN training](../benchmarks/torch_training.py), [JSON persistence](../storage.py).

| Boundary | RF now | PyTorch CNN now | Design consequence |
| --- | --- | --- | --- |
| Validate/resolve | Immutable profile; sorted sizes; round-major slots 1..9; attempts allocated in session | Immutable source profile and recipe; input size order preserved; ordinal 0..2; at most 6 slots | Preserve family order and identity; never infer one from the other |
| Prepare session | New folder; exclusive plan/session writes; session carries host/revision and attempt UUIDs | New folder; exclusive plan/session writes; slot trial IDs repeat across sessions | Global attempt key includes session and family; a slot label alone is not unique |
| Launch | Own child, redirected logs, hidden Windows launch; spawn OSError invokes recovery | Own child and redirected logs; spawn exception propagates; host/revision parameters unused | Record launch failure at parent; do not claim a started model |
| Worker claim | Exclusive worker-start.json | Exclusive worker-start.json | A second execution of the same folder is refused; no implicit resume |
| Runtime | load_factory failure becomes unavailable; context checked | Import/OSError/package failure becomes unavailable; runtime policy RuntimeError becomes unsupported | Capability, numerical failure and programming failure are distinct |
| Shared preparation | One in-memory pool; identities saved; cancellation check before pool generation | Generates master 256 and held-out 128 arrays; saves .npy files and hashes; no cancellation poll inside this preparation | Cancel acknowledgement is not immediate; process termination is separate |
| Trial start | start-N.json timestamp; append-only phase checkpoints | start-N.json slot marker; replaceable checkpoint-N.json | Markers establish only their recorded boundary, not progress beyond it |
| Training | One blocking fit; phase-boundary progress callbacks | 100 epochs; cancel polled before each batch; checkpoint after each epoch, before finite parameter checks | RF cannot interrupt inside fit; a CNN checkpoint is evidence, not proof later checks passed |
| Prediction | One untimed warmup, five timed calls; checkpoints per sample but cancellation checked at phase callbacks | One untimed warmup, cancel checked before each of five timed calls | RF five-call loop is not a per-sample cancellation boundary |
| Terminal write | trial-N.json then trial-N.json.commit; manifest lists every slot | trial-N.json then trial-N.commit; no RF-style manifest | Different commit filenames and aggregate formats remain family-owned |
| Reap/recovery | Reap, validate manifest or recover; forced flag distinguishes force interruption from unexplained worker error | Reap; outcomes infers interrupted for start marker without commit, not_run otherwise; no durable force cause | Lost termination cause stays unknown; do not relabel all interrupted work forced |
| Report/export | Read-only RF reader can retain valid rows despite a malformed row | CNN outcomes/summary can reject the entire operation on a malformed committed row/checkpoint | Isolated-row recovery is future work for CNN, not an existing guarantee |

RF recovery used by the supervisor writes immutable recovered-N.json and a manifest or
recovery-manifest. It is not an idempotent mutation API: an existing recovery filename
can make a repeated recovery fail. The separate
[RF offline reader](../reports/rf_experiment_summary.py) derives rows without writing recovery.
CNN outcomes is read-only but is not universally tolerant of corrupt files. Both legacy
readers remain the authorities for their own formats.

### Failure and exit subtleties

- RF's private worker returns zero if execute returns, even when its manifest has failed
  outcomes. CNN uses 0/1/130 for normal/failure/cancel paths, but a late cancel can coexist
  with valid completed trials. **Process exit code alone is not an experiment result.**
- RF fail-fast is path-dependent: outer invalid-data, persistence and unexpected exceptions
  stop later slots; a workload-returned invalid_result/error does not uniformly stop them.
  Do not claim a common stop policy is already implemented.
- CNN ValueError/RuntimeError within a trial sets failed and marks later slots not_run.
  An uncaught OSError, MemoryError or failure while persisting an outcome can escape to
  the process boundary; a write_failed outcome is not guaranteed.
- Both desktop controllers can call a run cancelled merely because a cancel/force event
  was set. That UI label is distinct from which trials actually finished and were saved.
- Both stop_now methods call terminate and wait without a bounded timeout/kill escalation.
  Normal controller finally blocks help cleanup while the parent lives; parent crash,
  power loss and orphan reclamation are not established guarantees.

## 2. Proposed normalized state and outcome model

Use a derived companion view initially. Retain raw family status, reason and evidence
references. The view is not a replacement worker protocol or arbitrary extension of old JSON.

Separate four axes: **execution** (what ran), **evidence** (what can be trusted),
**quality** (what output qualifies), and **control** (what was requested/acknowledged).
The [report contract](../reports/comparison_contract.md) defines quality and comparison.

| Lifecycle state | Entered when | Allowed next state / terminal resolution |
| --- | --- | --- |
| planned | Validated immutable plan names a slot | preparing, or not_run with recorded reason |
| preparing | Worker/adapter begins applicable runtime/data/model preparation | running, unavailable, unsupported, rejected, error, cancelled |
| running | Workload stage begins, with identified stage/work unit | persisting, cancelled, invalid_result, error, interrupted |
| persisting | Attempt has a candidate terminal record awaiting commit | terminal outcome only after validated commit; write failure or unknown persistence otherwise |
| terminal | No more work is scheduled for this attempt | Immutable; a retry is a new attempt |

These are proposed states. An older artifact does not necessarily reveal preparing,
running or persisting. Infer only what its evidence establishes and label inference.
Shared runtime/data preparation belongs to the session; it does not fabricate per-slot
training starts. A runtime failure may still resolve all planned slots as unavailable.

| Raw terminal outcome | Derived execution interpretation | Evidence/quality consequence |
| --- | --- | --- |
| ok | completed | Validate work and numbers separately; quality may pass or fail |
| cancelled | stopped cooperatively | Partial observations only; no full-work performance eligibility |
| interrupted | started, no trusted completed outcome | Cause unknown unless a durable control record proves it |
| not_run | no workload start established | Keep slot in planned denominator; no zero measurement |
| unavailable | required runtime/resource unavailable | No attempt timing implied; reason and failure stage retained |
| unsupported | available route rejects required policy/signature | Do not shrink/change precision to turn it into success |
| rejected | preflight/input/resource policy rejected work | Distinct from unavailable runtime or invalid computed result |
| invalid_result | computation violated validity contract | Diagnostic values retained; not eligible |
| error | unexpected execution failure | Preserve stage/traceback references; no unsupported inference |
| write_failed | persistence failed where explicitly recorded (RF) | Previously committed evidence retained; new terminal detail may be unavailable |
| invalid_report (reader finding) | execution may be unknown | Imported evidence invalid; never rewrite the original worker outcome |

Invalid configuration is a **pre-session validation error**, not a fabricated trial.
If a folder was partially created before validation/persistence failed, label it an
incomplete session; without a valid plan the intended trial denominator is unknown.
Evidence status is separately valid, partial, missing or invalid. Missing telemetry
does not make a completed CPU trial fail; it restricts only claims requiring that telemetry.

### Control/event contract for a future producer

Parent owns launch, cancel_requested, force_requested, process_exit/reaped and final
session closure. Worker owns preparation/stage/work progress and cancel_acknowledged.
Persistence owns commit acceptance. A request is not acknowledgement or proof of termination.
Events identify session, family, case, attempt, producer, producer-local sequence, stage,
event kind, monotonic timestamp with clock identity, and optional UTC/provenance. Do not
order events from different clocks by subtracting timestamps without an established mapping.
Sequence numbers order one producer; gaps are visible and duplicates are not extra work.

The first implementation packet does not introduce this full event stream. It derives
bounded lifecycle facts from existing evidence and records unknowns. Event persistence,
cross-process clocks and global causal ordering require a later producer contract.

## 3. Persistence, races and offline reconstruction

1. Validate source format and bounds before trusting paths/counts. Resolve references
   within the evidence root; reject traversal, symlinks, duplicate keys and nonfinite
   required values. RF safe_read already rejects symlinks; CNN file_hash/read_plan lacks
   the same complete policy. New companion readers must apply it explicitly.
2. Exclusive result writes serialize before opening, but can leave a partial file after
   an I/O error. They are not atomic transactions and do not fsync data or directory.
   A commit marker is accepted only with a matching digest, slot identity and valid body.
   A hash detects accidental change; it is not authentication against fabricated evidence.
3. RF scans at most 16 consecutive phase checkpoints and stops at a gap/invalid file,
   preserving the last valid predecessor. CNN atomic checkpoints write .pending, fsync,
   then replace with at most six PermissionError attempts (0.75 s total scheduled sleeps).
   This is bounded retry scheduling, not a wall-clock completion guarantee or directory
   durability guarantee. An orphan .pending file is not a committed checkpoint.
4. A result body with no valid commit remains uncommitted, even if it looks complete.
   A malformed committed result becomes an invalid-evidence entry. Recover independently
   validated siblings when the new reader supports it; do not silently trust their summary.
5. Preserve a valid terminal commit when a late cancel, force request or nonzero exit is
   also observed. Record the control event/exit warning; never downgrade saved success
   merely because termination was requested afterwards.
6. Start marker with no commit: retain a validated partial checkpoint and classify
   interrupted/unknown cause. No start marker/commit: not_run only when the plan is valid;
   expose that missing evidence cannot prove work was never attempted outside this protocol.
7. Reopen is read-only and works without ML dependencies. It must not invoke supervisor
   recovery that creates files, execute a saved script, restart work or overwrite evidence.
   Export to a new destination; a report-write error leaves raw evidence available.
8. Stable snapshots are required for comparison. A live folder can change between hash
   and read. A future reader must read bounded bytes once, hash and validate those bytes,
   and verify its snapshot references; otherwise report live/incomplete, not immutable.
9. If storage cannot accept the failure record, report persistence failure in the caller
   when possible, stop new work, and retain existing files. Never promise a durable error
   record on a full/unwritable disk. Complete filesystem-loss recovery is outside scope.

## 4. Resource ownership and limits

| Resource | Current owner/lifetime | Candidate policy |
| --- | --- | --- |
| Child process and redirected logs | Supervisor/controller; reap after completion or stop | Parent retains ownership until reaped; no next child while liveness is unknown |
| RF pools | Worker creates once; shared within RF session, fresh per-trial training copies | Release at RF worker exit; do not share with CNN because data semantics differ |
| CNN master arrays | Worker creates once and saves files; train/held tensors copied per trial | Release RAM at worker exit; preserve recorded arrays per declared disk-retention policy |
| Models/optimizers | Fresh each trial; RF explicitly deletes model, CNN locals are released | No reuse of trained state or warmup optimizer; no implicit model checkpoint retention |
| Evidence/checkpoints/logs | Session-owned files retained | Preserve for reopen; do not clean raw data when an export fails |
| Temporary .pending files | CNN checkpoint writer | Ignore on reopen; cleanup only recorded owned files, after worker exit |
| User imported files | User owns original | Read only; never put under benchmark cleanup rules |
| Persistent caches | No common shared service exists | Default off for composition; later identity/eviction/disk policy belongs to datasets |

Python object release is not a promise that RSS falls immediately. Allocator caching is
not a leak diagnosis. RSS/peak memory/energy require measured scope and method.

Current RF profile estimates managed arrays, not process RSS. Its hard_timeout_seconds
and process_memory_limit are null. CNN bounds sizes, trials and updates, but has no
general enforced wall-time or process-memory cap. Fixed work limits do not imply timing.
Do not introduce timeout classifications retroactively when no timer actually fired.

Any future enforced deadline must name owner, clock, work stop request, grace period,
force mechanism, escalation, reap deadline and cleanup budget, with native tests for
the target OS. Values must be chosen in a selected implementation; none are invented
here. If reaping cannot be confirmed, refuse the next workload and keep ownership unresolved.

## 5. Scenarios, discoveries and acceptance

The [scenario walkthrough](../../../docs/lifecycle_reporting_scenarios.md) exercises success,
partial epochs, unavailable runtime/telemetry, poor quality, write failure, incompatibility,
legacy provenance, corrupt evidence and late cancellation. Its data are synthetic.

| Finding | Owner / next action | Why not a broad rewrite now |
| --- | --- | --- |
| Different markers and recovery tolerance | MEASUREMENT-01: bounded CNN companion reader, retain family adapters | Shared raw format is unnecessary for an additive view |
| RF path-dependent stop behavior | DESIGN-SUITE-01: define outer chapter policy separately | Changing RF semantics would change old workflows |
| Unbounded terminate/wait and orphan uncertainty | DESIGN-LIFECYCLE-01 follow-up at implementation selection | Needs OS-specific native evidence; not solved by documentation |
| CNN persistence failures can escape without terminal record | MEASUREMENT-01 reader retains incomplete/corrupt outcomes | No guarantee of durable write_failed on failed storage |
| Cancelled UI label can coexist with complete commits | DESIGN-REPORT-01: show request and actual outcomes separately | Existing display is not rewritten in this contract task |

Acceptance for this design: state and ownership tables map to source, required scenarios
have explicit persistence/report consequences, and no future guarantee is described as
implemented. Runtime safety, fault-injection tests and visible interaction review remain
separate evidence. [Measurement packet](../../../docs/measurement_01_implementation_packet.md)
defines a bounded next slice; a general supervisor is out of scope.
