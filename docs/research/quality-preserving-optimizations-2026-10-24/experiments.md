# Proposed benchmark protocols

These 16 protocols have not been executed. Their parameter levels are starting points for a pilot, not literature-established universal thresholds. Set a quality margin and resource budget before selecting the winning configuration. Use the [evaluation record](evaluation-record-template.json) for every comparison, including failures.

Each protocol has a cheap diagnostic phase and, where needed, a task-level phase. Do not infer training convergence from a single-step gradient check, distributional equality from a finite sample, or deployment speed from an isolated operator.

## QX-01 — Exact operator and fused-kernel controls

Applies to QO-01. Use tiny tensors with a trusted high-precision reference, then representative production shapes. Sweep length, head dimension, dtype, masks, and raggedness. Compare forward outputs and gradients, including extreme-but-valid values and degenerate mask cases supported by the API. Record error distributions, actual dispatched kernel, memory and synchronized execution time.

The equivalence claim fails for mismatched masks or unacceptable numerical error. The performance claim fails when conversions or fallbacks erase the gain. Proceed to whole-model quality and latency only after the diagnostic checks pass. Map to BT-02/05/08 and DP-04/09.

## QX-02 — Compilation across deployment horizons

Applies to QO-02. Compare eager, cold compiled, warm compiled, and cached restart. Use a fixed-shape stream and a replay with realistic shape diversity. Suggested invocation horizons: 1, 10, 100, 1,000 and 10,000, extending only if needed to locate break-even.

Record preparation, recompilation, graph breaks, total wall time, steady-state latency, reserved memory and outputs. Include realistic infrequent shapes; do not prepare every shape for free. Reject a general speed claim if only warm execution improves while the intended job duration loses. Map to BT-01/05/23 and DP-04/06/09.

## QX-03 — Packing without changing the learning problem

Applies to QO-03. Start with the identical examples, boundaries, loss weights, global batch and optimizer updates. Compare padding, length bucketing and boundary-aware packing. Verify logits/loss for unpadded tokens and inspect gradients. Then run a separate retuned experiment exploiting larger batches.

Record useful tokens, padded tokens, actual attention work, examples per update and time-to-target. A packing method that exposes one example to another or changes normalization fails the exact-control claim; it can only continue as a declared training-policy change. Map to BT-08/18/21 and DP-04/09.

## QX-04 — Cache correctness and hit-rate sensitivity

Applies to QO-04/05. Replay identical requests in cold and warm conditions. Construct mixes with no shared prefix, partial reuse and extensive reuse. Include deliberate model/adapter/positional-state changes to test invalidation. Measure KV occupancy, fragmentation, lookup overhead, TTFT and full completion time.

Check output agreement under the numerical contract. Separate exact prefix matching from approximate response reuse. Sweep live-sequence lengths and arrival order at fixed logical request content. A warm-cache-only result is insufficient for a workload with frequent cold starts. Map to BT-03/09 and DP-04/08/09.

## QX-05 — Scheduling and disaggregation under SLO

Applies to QO-06/07. Replay timestamped requests and preserve offered load rather than slowing arrivals when the server is busy. Sweep load from underutilization through the tail-latency boundary. Compare chunk settings and colocated/separated phases with the same total allocated resources.

Record queueing, TTFT, token gaps, completion latency, rejection, cancellation, transfers and quality. Include all requests in outcomes. Report maximum load meeting quality and latency targets, alongside raw throughput. Low-load latency and near-saturation goodput may select different configurations. Map to BT-14/15/19 and DP-02/04/08.

## QX-06 — Checkpoint and offload correctness before capacity tuning

Applies to QO-08/09. Use a small model that fits without either technique. Hold global updates fixed and compare gradients, state and several optimizer steps; include dropout and representative mutable modules. Then increase working set until memory pressure becomes relevant.

Measure recompute, transfers, host RAM, storage, peak device memory and step time. Separately test larger microbatches with adjusted accumulation. Require task-level convergence if update semantics change. Record baseline OOM as infeasibility rather than assigning it zero throughput for a speed ratio. Map to BT-16/17/18/19 and DP-04/06/09.

## QX-07 — Input optimization with exact decoded-data controls

Applies to QO-10. Compare the same decoded records through alternate lossless encodings, worker counts, prefetch depths and deterministic caches. Hash decoded arrays and labels; check sample multiplicity and order. Vary available host memory and storage cache state.

For augmentation, verify that random views remain appropriately sampled instead of reusing one frozen view. Measure loader-only capacity and end-to-end training, including conversion. Stop increasing workers when contention harms the full system. Map to BT-17/22/30/31 and DP-06/07/08/09.

## QX-08 — Mixed precision with delayed-failure tests

Applies to QO-11/12. Begin from identical checkpoints/data order and compare the full precision recipes, not just dtype flags. Test early and late checkpoints. Record gradient ranges, scaling, skipped updates, loss, validation, wall time, memory and energy.

A short run can identify an immediate failure but cannot qualify the whole training horizon. Promote only promising settings to longer runs and repeated seeds. Include rollback and wasted work in lifecycle cost. A throughput gain paired with missing the declared target is a quality regression. Map to BT-02/18/21/30 and DP-10/11.

## QX-09 — Quantization calibration and domain shift

Applies to QO-13/14. Freeze a full-precision checkpoint and compare available weight-only and weight/activation formats with efficient kernels. Use separate calibration, tuning and final test subsets. Vary calibration domain and length while recording the same calibration budget.

Evaluate code, math, instruction constraints, factual tasks, multilingual inputs and representative outliers as relevant. Measure fixed-batch prefill/decode and capacity-tuned serving separately. Include calibration and packing costs. A strong average cannot override a failed required subgroup gate. Map to BT-02/05/06/32 and DP-02/04/09/10/11.

## QX-10 — KV memory versus retained capability

Applies to QO-15/16. Compare full cache, quantization and eviction separately before combinations. Sweep retained bytes rather than assuming equal nominal bitwidth implies equal memory. Include metadata and higher-precision residual regions.

Test evidence at different positions, multi-instruction order, long decoding, multiple queries on one context and multilingual inputs. Record final quality, output length, compaction/dequantization cost and full latency. Report both matched batch and matched memory results. Map to BT-06/07/09 and DP-04/08/10.

## QX-11 — Speculation across acceptance and load

Applies to QO-17. Fix target, tokenizer, decoding policy and stopping rules. Use a small categorical sampler test with known distributions to expose acceptance/correction bugs, followed by real prompt categories. Sweep available draft lengths and concurrency; include a no-speculation reference in the same engine.

Record attempted versus committed tokens, draft time, verification time, memory and latency. Explicitly test a poorly matched draft. Reject throughput based on attempted tokens. Validate the combined original-model quality separately if target quantization is enabled. Map to BT-10/15 and DP-04/10/11.

## QX-12 — Sparsity: zeros, format and batch

Applies to QO-18. Compare dense original, pruned dense, and compressed sparse representations of the same pruned weights. This isolates pruning's quality effect from sparse execution. Add recovery training as a separate stage.

Sweep small/large batches and supported shapes. Record kernel dispatch, metadata, conversion cost, task quality and full-model time. A dense-zero implementation tests pruning but not sparse acceleration. Include a baseline compiler setting for both representations to avoid crediting compilation only to one side. Map to BT-02/04/05/32 and DP-01/09.

## QX-13 — Adaptation at equal new-task and retention targets

Applies to QO-19. Compare full tuning, LoRA and QLoRA on the same base checkpoint, data and evaluation split where feasible. Tune each with a declared equal search budget. Sweep adapter rank/placement and record the precision of the frozen base.

Evaluate learning and retained capabilities jointly, with training time, GPU memory and deployment cost. If an option cannot reach the joint target within budget, retain it as nonattainment. Do not substitute parameter-count reduction for a runtime result. Map to BT-18/21 and DP-02/10.

## QX-14 — Fewer diffusion steps at useful image quality

Applies to QO-20. Compare original sampler and suitable distilled model at supported step counts and guidance settings. Freeze evaluation prompts and include fine detail, text, multiple objects and atypical resolutions. Keep evaluator and sample count fixed.

Record adherence, artifacts, diversity, applicable image metrics, denoising time and full request time. Include encoder/decoder work and teacher/distillation preparation. Use blinded human review on sampled disagreements. Any universal visual-quality claim remains unqualified until those metrics and uncertainty are established. Map to BT-28/29 and DP-06/10.

## QX-15 — Approximate components in downstream systems

Applies to QO-21/22/23/24, as four separate experiments, not a combined leaderboard. ANN: hold vectors/queries fixed, build an exact reference subset, sweep search effort and check downstream quality. Graphs: hold split/features fixed, compare sampling and full reference where feasible, measuring convergence. GP: sweep conditioning/tolerance and compare posterior quantities to a stable small reference. Trees: sweep bins with fair tuning and fixed feature semantics.

Include index/partition/preconditioner/bin preparation. Report task-specific constraints; recall, residuals, node accuracy and AUC are not interchangeable. Map respectively to BT-03/27, BT-26, BT-25 and BT-24; DP-01/02/03/05/08/10 as applicable.

## QX-16 — Composition and sustained deployment

Select two individually qualified optimizations and run baseline, A, B and A+B. Repeat at low load and near the relevant transition, with both cold and sustained states. Hold the quality contract fixed. Record changes in bottleneck, memory, failures and total cost.

Use an optimization pair relevant to the actual system, such as quantization/speculation or packing/checkpointing. Do not multiply isolated speedups. For laptops, run under a recorded power and thermal configuration; for clouds, include replica churn and cold starts. Map to the component BT/DP identifiers and add BT-30/32 where appropriate.

## Common execution and decision rules

Randomize or interleave baseline/candidate order to reduce temporal bias, while retaining separate cold-start trials. Synchronize the relevant accelerator boundary for microbenchmarks and measure end-to-end wall time independently. Record warmup, repetitions, raw samples and uncertainty. Avoid treating asynchronous launch time as execution time.

Use a staged budget: diagnostic correctness first, short performance screening second, final held-out quality and sustained measurement third. Equal budget does not require identical hyperparameters; it requires a declared fair opportunity to tune each method. Record the search and rejected configurations.

Use a predeclared noninferiority margin and justified confidence interval for quality. A failed quality gate disqualifies a speed win; an inconclusive gate remains inconclusive. A qualified memory/latency tradeoff should be reported as such. None of these protocols requires downloading every named benchmark before the small controlled tests are useful.
