# CPU CNN training on the configurable experiment foundation

Status: implemented CPU revision two, 2026-10-22; original design selected 2026-10-21.
The owner authorized implementation and explicitly approved recipe revision after the
original learning gate failed. This document's recipe below now describes revision two.
[Implementation evidence](../diary/sessions/2026-10-22-cnn-implementation-01.md) separates
source/native/package verification from outstanding visible GUI/browser review.
The [task queue](../agent-design-and-project-goals-documentations/task_tree.md) owns activation.

## Scope and existing behavior

Question: how do training duration and held-out classification quality change between
128 and 256 synthetic training images under a fixed tiny CPU CNN recipe?
This is a controlled synthetic benchmark, not evidence of real-world image-model performance.
Runtime overhead can dominate this small workload; it is not a general CPU ranking.

The existing [NumPy CNN](cnn_experiment_design.md), `cnn` commands and saved formats
remain supported unchanged. That workload manually implements gradients in float64.
The new float32 PyTorch workload has a distinct identity; its timings are not interchangeable.
The default CPU/RF benchmark, RF validators and report readers remain unchanged.
The [RF foundation](configurable_rf_experiments_design.md) supplies lifecycle patterns,
immutable plans, per-user storage, child workers and offline presentation, not CNN mathematics.

## Runtime decision and qualification gate

Observed project environment: Python 3.14.7, MSC AMD64, Windows 11 build 26200;
host machine reports ARM64. Interpreter platform is win-amd64, first wheel tag
cp314-cp314-win_amd64, Py_GIL_DISABLED=0. Installed NumPy 2.5.4, SciPy 1.18.1,
scikit-learn 1.9.1 and PyInstaller 6.22.3 must remain intact. Neither torch nor
tensorflow is installed. Host architecture must not be substituted for interpreter ABI.

| Candidate | Current official evidence, checked 2026-10-21 | Decision |
| --- | --- | --- |
| PyTorch CPU | [Official index](https://download.pytorch.org/whl/cpu/torch/) lists torch-2.14.1+cpu-cp314-cp314-win_amd64.whl; [Windows guide](https://pytorch.org/get-started/locally/) includes Python 3.14 | Select 2.14.1+cpu for qualification; matching wheel is eligibility, not proof of import, emulation, NumPy interoperability or frozen execution |
| TensorFlow | [Install guide](https://www.tensorflow.org/install/pip) has inconsistent version prose; its 2.21 Windows wheel table lists Python 3.10–3.13 and does not establish this 3.14 ABI | Do not downgrade the working environment to force this choice |
| Existing NumPy CNN | Already implemented in the repository, with source acceptance recorded separately | Preserve as its own reference workload; it does not measure a mainstream autograd runtime |

Before implementation, create an isolated qualification environment with the same Python
ABI and constraints for existing installed dependencies. Resolve exact CPU wheel and
transitive versions, save wheel hashes/licenses and resolver report, and reject conflicts
instead of modifying `.venv`. Test import, NumPy tensor interchange, CPU convolution,
backward and SGD with finite results, thread APIs and deterministic mode. Record DLL,
instruction-set/emulation and backend failures verbatim. No silent version/device fallback.
If qualification fails, return a concrete blocker and revise this decision explicitly.
The design stage performed no installation. The separately authorized implementation
stage qualified the isolated runtime and extracted package; see the implementation evidence.

Retain two launchers and one shared dependency directory in a new CNN-enabled build,
with lazy runtime imports so RF, validation and offline reports do not require torch.
Use the existing static private worker dispatch, extended with a typed CNN route.
PyInstaller collection must include torch native libraries and metadata; inspect hooks,
missing DLL warnings, licenses, startup latency and distribution size rather than assuming
the RF spec suffices. Do not include torchvision, CUDA, compiler/JIT or model downloads.
[PyInstaller bundles are platform/interpreter specific](https://pyinstaller.org/en/stable/operating-mode.html).
Extract into a new directory and test without external Python or dependence on launch cwd.
An AMD64 build on this ARM64 host does not prove native ARM64 or clean-machine support.
Profiles and evidence remain in existing per-user/external paths, never `_internal`.

## Typed profile, plan and identities

Implemented frozen `TorchCnnProfile` and `TorchCnnPlan` types own validated wire snapshots.
CNN-specific slot/observation records remain separate from RF records. No universal dataset/model/optimizer registry.
Profile version `torch-cnn-profile-1` exposes question (1–500 characters), unique ordered
training sizes (nonempty subset of [128,256]), trials_per_case (integer 1–3), and
dataset_seed/model_seed (integers 0–2147483647, defaults 42/43).
All other settings below are explicit constants expanded in preview. No editable device,
precision, shape, optimizer, epoch count, learning rate or thread controls initially.
Strict JSON rejects duplicate/unknown keys, booleans as integers, nonfinite numbers,
unsupported versions and files over 64 KiB. Validation/preview do not import torch or run work.

Plan version `torch-cnn-plan-1` freezes source profile bytes/hash, canonical parsed profile,
all recipe constants, ordered cases and trial slots, seeds, expected steps and work bounds.
Resolve deterministically without timestamps, machine discovery or output paths in its
content identity; session metadata records these separately. Execute saved plan bytes and
verify their digest; never reread the editable profile. Case identity excludes session ID;
trial identity includes plan/case/ordinal. Exact runtime versions and effective settings are
execution provenance, not guessed at resolution. Dataset recipe identities are in the plan;
actual content hashes are recorded after preparation and checked for reuse.

Use separate `torch-cnn-session-1`, `torch-cnn-trial-1`, `torch-cnn-summary-1` readers.
No reinterpretation of RF or legacy `cnn-*-1` records. Unknown versions fail actionably;
future migration is explicit, non-destructive, retains original bytes and records provenance.
Semantic changes to data, math, stopping, precision or timing require a workload revision.

## Synthetic data and repeatability

Dataset `synthetic-lines-f32-2`: contiguous NCHW images, one 16x16 channel; integer
labels alternate 0=horizontal and 1=vertical, yielding balanced classes. For each image,
use PCG64(SeedSequence([dataset_seed, split, image_index])), split 0=train, 3=held-out.
Draw float64 uniform noise in [-0.1,0.1) for 16x16 pixels, then an integer coordinate
uniformly in [1,14], add 1 to the complete corresponding row or column, cast once to
little-endian float32. No normalization, augmentation, resizing or label-derived input.
Labels use little-endian int64. This is a new recipe, not a conversion of saved legacy data.

Generate one 256-image training pool and an independent 128-image held-out set per session;
128-image training case uses its first 128 images. All trials reuse immutable arrays.
Never shuffle in place or train on held-out data. Held-out noise/positions are independently
sampled; shared structural patterns are intentional. No tuning or early stopping on held-out
results. Save SHA256 of each array's sorted compact ASCII JSON dtype/shape header, LF,
then C-order bytes; record training-prefix and held-out hashes plus generator source/version.
Persist the small arrays as evidence with bounded non-pickle loading so offline inspection
does not require regenerating them. Record preparation and tensor-copy time separately.
[NumPy repeatability](https://numpy.org/doc/stable/reference/random/compatibility.html)
has build/environment conditions; seeds alone are not a cross-version identity guarantee.

Trial ordinal t starts at 0. Initialization uses PCG64(SeedSequence([model_seed,0,t]));
epoch permutation uses PCG64(SeedSequence([model_seed,1,t,epoch_index])). Same trial
ordinal uses matched seed streams across sizes, but each trial has fresh parameters,
optimizer and tensors. Training samples are reused; trials are independent training
attempts with differing initialization/order, not independent datasets. Cross-size
observations share data and seeds and must not be presented as independent populations.

## Fixed workload and correctness

`torch-tiny-lines-sgd-cpu-2`: eager CPU Conv2d(1,4,kernel=3,stride=1,padding=0,bias=True),
ReLU, mean over both 14x14 spatial axes, Linear(4,2,bias=True): 50 trainable scalars.
Initialize convolution weights from the initialization stream with normal std sqrt(2/9),
then linear weights with std sqrt(2/4), zero biases; cast to float32 and copy in that order.
Do not retain framework default initialization. Save initial/final parameter digests.
Inputs, weights, activations, gradients and optimizer arithmetic are float32; labels int64.
Request IEEE float32 backend behavior, no autocast/reduced precision/compilation; record
effective backend flags and build configuration. Internal kernel accumulation order is
runtime-dependent, not a promise of bitwise hardware equivalence.

CrossEntropyLoss on logits, mean reduction. SGD lr=0.1, momentum=0, weight_decay=0,
nesterov=False, foreach=False, fused=False; zero_grad(set_to_none=True) each batch.
Batch size 32, fixed 100 epochs, fresh epoch permutation, no early stopping/scheduler.
128/256 sizes take 400/800 optimizer steps per trial, at most 3600 per six-slot plan.
No DataLoader workers, downloads or concurrent trials. Dataset arrays are under 0.4 MiB;
runtime, activation and allocator memory are additional and must be measured, not bounded
by that estimate. Request validation bounds work; no hard RAM or elapsed-time guarantee.

Require expected shapes/counts, finite initial/final logits/loss/parameters and gradients
checked at epoch boundaries, valid class predictions and exact completed-step counts.
Keep train and held-out loss/accuracy distinct; measure initial and final quality outside
training timing. Fixed-fixture qualification must demonstrate falling training loss and
held-out accuracy >=0.75 for each of the six specified acceptance trials. These are
prospective gates, not observed learning results. If this recipe fails, revise/version it
before release; never silently add epochs or select a favorable seed. Ordinary user-seed
runs retain low-quality finite results with an explicit quality warning, not hidden exclusion.
Nonfinite results are invalid_result with diagnostics and partial observations retained.

## Threads, timing and instrumentation

Worker requests intra-op=1 and inter-op=1 before model/tensor computation; inter-op set
once in the fresh process. Record requested values and getter results, thread environment,
threadpool inventory where available and process thread observations separately.
These APIs do not control every library/OS thread or guarantee affinity/exclusivity.
See [intra-op timing requirement](https://docs.pytorch.org/docs/2.14/generated/torch.set_num_threads.html)
and [one-time inter-op setting](https://docs.pytorch.org/docs/2.14/generated/torch.set_num_interop_threads.html).
Use deterministic algorithms with errors rather than warnings/fallback; record settings.
[PyTorch reproducibility](https://docs.pytorch.org/docs/2.14/notes/randomness.html) does not
promise identical results across releases/platforms. Unsupported required controls produce
unsupported; missing runtime produces unavailable. CPU is the only accepted device.
Any future accelerator inventory must separate detected/requested/supported/effective;
this stage adds no GPU implementation or CPU fallback for accelerator requests.

Warm up once per trial with one batch forward/backward/update on a disposable model and
optimizer; discard them and reset all trial state before initial quality and timed work.
This warms runtime caches, not the measured model. Record warmup count separately.
Use perf_counter_ns for each epoch, including permutation, batch gather, zero_grad,
forward/loss/backward/update and cooperative cancellation polling. Epoch-end finite checks,
quality evaluation, serialization and progress I/O are outside epoch brackets. Buffer
observations; flush/checkpoint between epochs. Primary training seconds is the sum of
completed epoch durations for a completed trial; label partial durations as partial only.
Also save full training-stage wall time, including epoch boundary checks/checkpoints, so
excluded overhead is visible. Imports, generation, initialization, warmup and final quality
have separate stage durations. No subtraction of estimated overhead from measurements.

Save epoch durations, step counts and boundary status; no per-step timers or profiler by
default. Epoch observations are correlated within a trial, not extra trials. Checkpoint
instrumentation has real cache/scheduling cost; qualification compares instrumented versus
minimal loop on the same fixture, reports overhead, and does not claim zero overhead.
Prediction uses eval/inference mode, one untimed full held-out warmup and five separately
timed full held-out passes, no batching changes. Time forward logits only; argmax/accuracy
are outside. Save all five samples in seconds and their trial median; no GPU synchronization
claim applies to CPU execution. Trial-to-trial time spread combines runtime noise and
stochastic training effects. Background load, power state, thermal history and emulation
remain confounders, captured where available rather than asserted controlled.

## Foundation integration and evidence

Keep RF-specific validators and public service signatures intact. Extract only identical
atomic writing, owned-child supervision, cancellation and recovery mechanics as needed.
Use an explicit union/tag for RF versus Torch CNN at dispatch; each owns strict profile,
plan, prepared data, trial execution and evidence validators. No arbitrary code in profiles,
plugin loading, universal Cartesian product or freely interchangeable optimizer components.
Workers receive an immutable saved plan path/digest and explicit output root. Both GUI
and CLI call the same CNN resolve/execute/export services; measurement stays out of UI loop.

Predeclare all trial slots and preserve ok, invalid_result, error, unavailable, unsupported,
cancelled, interrupted and not_run outcomes, with write failures surfaced separately.
Cooperative cancellation checks batch boundaries and records partial epoch steps; a native
operation can delay acknowledgement. Force-stop reaps the child and recovers committed
epochs/trials; lost in-flight observations are unknown, never zero or successful.
No automatic retries/resume training; a new run is a new session. Preserve completed data
even when later report writing fails. Never overwrite an existing output directory.

Save original/resolved configuration, hashes, source/build revision, Python/NumPy/torch
versions, wheel/build/backend metadata, OS/host/interpreter architectures, thread requests
and observations, timestamps, data/parameter digests, raw epochs/prediction samples, losses,
accuracies and per-slot reasons. Offline JSON/Markdown/self-contained HTML use only saved
evidence and must not import torch, rediscover hardware or unpickle model objects.

Within each compatible case show one training duration, prediction median and held-out
quality per successful trial; mean/median/min/max and sample SD (n-1) across trials, SD null
for n<2. Each metric states contributing trial IDs/n and exclusions. Show low-quality
warnings and all incomplete outcomes; no invented error bars for one trial. Epoch curves
remain per-trial; five prediction samples are never pooled as five independent fits.
Compare only matching workload/data/timing/precision/runtime/effective-thread conditions,
apart from explicitly varied size; show incompatible groups separately. No pooled score,
rankings, causal hardware diagnosis or comparison to legacy NumPy as equivalent work.

Implemented sibling namespaces `cnn-profile` (list/export-preset/validate) and
`cnn-experiment` (preview/run/export) use the typed CNN services. Command examples and
verified packaged invocation syntax are in [the command list](../command_list.md).
Preserve legacy `cnn` commands. Keep structured stdout, diagnostics stderr, output collision
rules and exit statuses 0/1/2/130 consistent with RF. UI adds only the supported sizes,
trials and seeds, preview/import/export, with RF default still selected. No current command
documentation should advertise these before implementation and native verification.

## Bounded acceptance and ordered work

Acceptance profile: sizes [128,256], three trials each, dataset_seed=42, model_seed=43.
Six visible outcomes, 400/800 steps per completed trial, 100 epoch observations and five
prediction timing samples per trial; data hashes shared as specified and initial models
fresh. Six runs must meet the prospective learning gate without tuning held-out results.
Tests cover deterministic resolution/data, seed separation, held-out exclusion, fresh
optimizer/model, loss/gradient agreement on a small analytical fixture, exact step counts,
timing boundaries, cancellation/force-stop/failed/unstarted evidence, malformed versions,
offline aggregation fixtures, and unchanged legacy readers/default behavior.

Implementation order/dependencies are owned by the task queue: qualify runtime; implement
typed profiles/data/model; integrate saved-plan lifecycle; add offline reports/public CLI;
desktop integration; frozen acceptance. Each needs separate authorization. At the final
gate run repository pytest/Pyright/Ruff checks and bounded native source/extracted tests.
Verify GUI/CLI plan equivalence, offline reopening with no torch import, cwd independence,
no external Python, invalid requests and profile/evidence survival across replacement.
Record native development-machine, simulated lifecycle, visual/manual and clean-machine
evidence separately. Existing release and RF manual acceptance obligations stay open.


## Revision two implementation and acceptance

The original 20-epoch recipe reduced loss but failed the >=0.75 held-out accuracy gate
for trial ordinal 2 at both sizes (0.140625 and 0.6015625). Those failures are retained.
On explicit owner approval, 100 epochs were calibrated on independent development split 2.
All six development trials passed. Settings were frozen before evaluating new split 3;
all six passed (0.984375–1.0 accuracy). Split 1 is retired from new acceptance; no seed
selection or extra epochs depend on individual user outcomes. Both data/workload IDs
advance to revision two; prior NumPy CNN/RF formats and defaults remain untouched.

Implementation reuses strict JSON helpers, immutable plan/service patterns, source hashing,
storage, the custom desktop window and controller lifecycle, and shared frozen launcher
dispatch. CNN-specific parsing/training/evidence/statistics remain explicit. `TorchController`
reuses desktop job/cancellation/poll state; both supervisors expose start/poll/cancel/stop_now.
The core environment does not import/require torch; the optional environment and `--cnn`
build are separate. GUI seeds, sizes and trial counts are bounded; other settings stay fixed.

Source and extracted console/native GUI-worker tests passed, including six outcomes,
fresh initialization, actual held-out quality, offline export, cancellation and legacy defaults.
The native GUI worker test is not a visible application walkthrough. One withdrawn-widget
check verified preview settings, edit invalidation and profile persistence. HTML is a
self-contained report with native details disclosures and accessible per-trial meter plots;
rendering/keyboard review remains manual. Report aggregation uses trial IDs and never counts
epochs/prediction samples as additional trials. Raw timing and stage wall time remain separate.

A transient Windows/OneDrive checkpoint replacement lock was observed; bounded retries
outside epoch timing address transient sharing errors. Persistent write failure exits the
worker; committed evidence and the last valid checkpoint remain recoverable as interrupted,
with diagnostic traceback in stderr. This is not a hard storage/memory/time guarantee.
Profile source-byte hashes can differ after JSON reformatting while resolved recipe/settings
remain equivalent; comparisons use settings and data identities, not identical file whitespace.

Remaining limits: one development host, AMD64 interpreter on ARM64 Windows; no clean-machine,
other-platform, accelerator or real-world image-model claim. The package contains runtime
dependencies only when built with --cnn; current RF-only distribution is preserved.
All later scope remains governed by the task queue; no publication or uploads are authorized.
