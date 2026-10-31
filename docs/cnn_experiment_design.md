# CNN-EXPERIMENT-01: configurable CPU CNN experiments

Owner: Project Maintainer. Activated 2026-10-20 by the user's request to implement CNN training
with gradient descent and reproducible configurable datasets. Implemented and verified for the source CLI;
[acceptance evidence](../diary/sessions/2026-10-20-cnn-experiment-01.md) distinguishes
automated checks and native Windows CPU runs from unverified packaged/other-host behavior.
This is one bounded stage extending US6a-c and US3, not activation of all H1-H5.

## Plan and dataset contract

`cnn-plan-1` contains question, varied_axes, trials and 1-4 named explicit cases.
Each case has rows (image height), columns (image width), examples, evaluation_examples,
seed, model_seed, epochs, batch_size and learning_rate. Unknown keys/versions, duplicate
names, booleans as integers and nonfinite values fail before allocation. The declared
axes must exactly match the case differences; both seeds remain fixed across cases.
Defaults live in the new example plan, not in the legacy benchmark configuration.

`lines-1` generates single-channel dense C-order float64 images. Balanced alternating
labels: 0 horizontal line, 1 vertical line. Each image starts with uniform [-0.1,0.1)
noise; add 1 along one full interior row/column selected uniformly. No fitted preparation.
PCG64 SeedSequence([seed, split, image_index]), split 0=train, 1=evaluation. At a fixed
shape larger counts retain smaller prefixes; different shapes need not share values or
learning difficulty. Evaluation is never used to update weights. Store train/evaluation
hashes, shape, bytes, class counts, NumPy version and configuration. Canonical array hash:
SHA256 of sorted compact ASCII JSON {dtype,shape}, LF, little-endian C-order bytes.
Seeds alone do not promise byte identity across future library versions.

## Workload and limits

`numpy-cnn-sgd-1`: 4 valid 3x3 convolution filters + bias, ReLU, global spatial mean,
4x2 dense head + bias, stable softmax cross-entropy. 50 parameters, float64 storage,
compute and accumulation. Normal initialization standard deviations sqrt(2/9), sqrt(2/4),
zero biases. Each trial uses fresh model PCG64(model_seed+trial) and shuffle RNG
PCG64(model_seed+trial+1). Mini-batch SGD, no momentum/weight decay, one shuffle each epoch,
final partial batch included. Fixed epochs; no early stopping/time-to-quality claim.
Independent trials are distinct from the successive epoch timings and 3 predictions.

Bounds: rows/columns 6-32; even train/evaluation counts 8-256; epochs 1-30;
batch size 1-64; learning rate (0,1]; seeds 0..2^32-4; trials 1-3; cases 1-4.
Reject over 100M estimated convolution multiply-adds per case or 200M per plan including
trials, or 64 MiB estimated managed arrays. Estimates include forward/backward and quality/
prediction passes, but are not total FLOPs, observed memory or hard enforcement.
No hard timeout, resume, thread controls, GPU/NPU, framework installation or downloads.
This NumPy reference is deliberately not described as optimized framework performance.

## Measurement and quality

Generation timing covers generators only; hashes are outside it. Initialization timing
includes model creation and initial parameter hashes. Initial train quality is outside
training timing. Each epoch includes shuffle, batch gathering, forward/backward, updates,
finite checks and progress counters. Training duration is the sum of completed epochs,
not lifecycle elapsed time. Evaluation times final train and held-out loss/accuracy.
Prediction uses the trained immutable model, one untimed warmup, three full held-out
passes (batching, allocation, finite checks included); equality checks/hashes are outside
prediction timing. Hardware discovery, persistence and report rendering are excluded.
Raw samples, update counts and initial/final parameter hashes remain available.

Finite computation and fixed work completion define success. Report quality separately:
initial/final training loss, final training and held-out accuracy/loss, balanced-majority
baseline 0.5 and whether it was exceeded. No required performance trend. A deterministic
tiny correctness fixture must learn the generator and analytical gradients must match
central differences for all 50 parameters; this is not hardware-performance evidence.

## Persistence, comparisons and CLI

`python -m hardware_benchmark cnn validate PLAN.json` emits a JSON resolved preview without
discovery/generation/execution. `cnn run PLAN.json --output-dir NEW_DIR --host-label LABEL
--source-revision REV` runs serially and emits machine-readable status/result location.
`cnn summarize SESSION_DIR --output-dir NEW_DIR` reads saved evidence without execution.
Exit 0: valid preview/all trials valid and successful; 1: invalid data, incomplete trial,
read/write failure; 2: CLI syntax. Never overwrite a directory or existing artifact.

New formats `cnn-session-1`, `cnn-trial-1`, `cnn-summary-1` do not change CPU/RF formats.
Save immutable plan.json including requested/resolved plan, source hashes, declared
revision/host label, hardware discovery, Python/NumPy/psutil/application/platform versions,
requested CPU/float64, known NumPy CPU implementation and unknown effective thread count.
The plan identifies recipe/workload versions through the versioned format/preview.
Before each attempt save an exclusive started marker; save its outcome before the next
attempt. Memory/numeric errors and keyboard cancellation retain completed progress;
cancellation leaves later attempts unstarted. Unexpected exceptions surface. Abrupt death
leaves a started marker interpreted as interrupted. Write failure stops execution; offline
summary reveals absent/invalid reports. Exclusive writes are not crash-atomic or backups.

Offline import limits: 1 MiB/file plus existing depth/node/container limits, strict UTF-8,
duplicate-key and nonfinite rejection. Strict field/version/identity/count/quality/timing/
dataset checks; fixed local filenames, no external references. Invalid outcomes are visible
and contribute no metrics. Same dataset specifications must match hashes within a session.
Different configurations may be compared only as the declared experiment, never pooled as
identical work. Retain all individual trial rows; no cross-session ranking or universal score.
JSON retains partial results; Markdown displays coverage and completed-trial metrics.
Fixed case order, unknown power/thermal/load/thread conditions and geometry/task changes
limit attribution. Short durations may be dominated by overhead; no bottleneck claim.

## Stage boundary and acceptance

Deliver reusable example plans, shared validation/execution services, source CLI and offline
JSON/Markdown evidence. Preserve legacy commands, RF and baseline defaults/readers.
Verify data identity/prefixes/splits, numerical forward/gradient correctness, learning/reset,
bounded malformed plans, no work during preview, complete/incomplete/corrupt evidence,
immutable output and offline summary. Run full pytest, strict Pyright, Ruff lint/format,
diff/link checks and a small native source-CLI experiment with actual hashes/evidence.

Desktop profile controls and native packaged CNN execution are a later stage. Existing
packaged desktop builds do not gain this command merely because source code changed.
US6's whole consistent-GUI/packaged acceptance remains open. Native Linux/macOS, Surface,
accelerators, framework comparison and hard resource supervision remain unverified.

## CNN foundation design selection

CNN-FOUNDATION-DESIGN-01 (2026-10-21) selects a separate typed PyTorch CPU
[training design](cnn_training_foundation_design.md). It owns proposed
runtime qualification, synthetic data, fixed training/timing semantics and foundation
integration. This is design only: legacy NumPy CNN, RF defaults and their saved
formats remain unchanged. Implementation requires separately authorized stages.
