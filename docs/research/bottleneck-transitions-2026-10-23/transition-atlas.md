# Transition atlas and experimental protocols

This is a proposed experimental catalogue, not a set of measured results. Read the [report](report.md) for equations and assumptions and the [evidence ledger](evidence-ledger.md) for research support. IDs identify mechanisms, not universal model labels. Each experiment should produce a boundary interval or an explicit “not observed within the feasible region” result.

## Common execution and interpretation rules

Fix model revision, quality requirements, runtime, precision, topology, and operating policy unless they are the declared sweep axis. Use a broad sweep, refine around changes, and repeat boundary-adjacent points. Save raw phase timings and telemetry. Retain failed and out-of-memory points. Run heavy profiling separately if it changes timing.

A boundary claim needs more than a knee: component attribution plus a discriminating intervention. If intervention is impractical, label the result correlational. Record alternative explanations and the evidence against them. Do not force a transition into a single number when different phases cross at different points.

## A. Arithmetic, memory, and implementation

### BT-01 — Launch/dispatch overhead to useful device work

**Hypothesis:** For very small repeated operations, host launch and scheduling are exposed; larger shapes or grouped execution amortize them.

**Sweep:** Operation size and repetition count; compare eager execution with supported graph capture or fusion. Keep total mathematical work comparable where possible.

**Observe:** Host/device timeline, kernel duration, gaps, CPU time, and complete loop duration. **Intervention:** Capture a stable graph or batch small operations; verify numerical equivalence. **Alternative:** Low occupancy or memory latency inside kernels. If device kernels remain slow while host gaps disappear, dispatch was only part of the limit.

**Boundary record:** Shape interval where exposed host gaps cease dominating, including compilation/capture amortization. Do not report host enqueue time as kernel time.

### BT-02 — Streaming weights to arithmetic in dense projections

**Hypothesis:** Increasing independent token rows improves weight reuse until arithmetic or another resource becomes limiting.

**Sweep:** GEMM row count, holding inner/output dimensions and precision fixed. Repeat representative model projections rather than only square matrices.

**Observe:** Effective FLOP/s, DRAM bytes, kernel identity, occupancy, and latency. **Intervention:** Compare shapes with higher reuse and examine sensitivity to effective bandwidth versus compute capacity. **Alternative:** Cache reuse, tile quantization, or a tactic switch.

**Boundary record:** Predicted and measured ridge intervals; identify whether capacity prevents reaching them. Use actual dense precision throughput, not sparse or unrelated precision marketing peaks.

### BT-03 — Cache-resident to DRAM-resident working set

**Hypothesis:** Increasing active working set reduces cache hits and raises external-memory traffic.

**Sweep:** Working-set size and reuse distance with otherwise matched operations; test warm and deliberately cold conditions separately.

**Observe:** Cache hit metrics, DRAM traffic, latency, and address distribution. **Intervention:** Change access ordering or hot-set size without changing operation count. **Alternative:** Kernel or allocation changes.

**Boundary record:** Effective working-set interval, not nominal cache size alone. Associativity, competing traffic, and cache policy can make the usable boundary smaller or diffuse.

### BT-04 — Memory latency to bandwidth saturation

**Hypothesis:** More independent requests first hide latency and then saturate bandwidth.

**Sweep:** Independent lookup streams, workers, or query batch; hold total accessed distribution fixed where possible.

**Observe:** Outstanding requests if available, dependency stalls, achieved bandwidth, and request latency. **Intervention:** Increase independence or improve locality. **Alternative:** Instruction issue or synchronization limits.

**Boundary record:** Concurrency interval where bandwidth stops increasing. Low bandwidth alone does not establish a bandwidth bottleneck; it can indicate insufficient parallelism.

### BT-05 — Tile, wave, or algorithm discontinuity

**Hypothesis:** A small shape change creates extra tiles/waves or selects another implementation.

**Sweep:** Dense samples around alignment and suspected tactic boundaries, including nearby off-by-one shapes.

**Observe:** Exact kernel identity/configuration, tile grid where accessible, workspace, duration, and FLOP/s. **Intervention:** Hold a kernel/tactic fixed when the library permits, then compare automatic selection. **Alternative:** Cache or capacity effects.

**Boundary record:** Implementation-specific discontinuity and software version. A neighboring slower shape is not proof that more arithmetic caused the entire slowdown.

## B. Language models and serving

### BT-06 — Weight traffic to KV traffic in decode

**Hypothesis:** At fixed architecture, total live context and batch increase KV reads relative to repeated weight reads.

**Sweep:** Two-dimensional batch × context; repeat weight and KV precisions independently if supported.

**Observe:** Attention/projection time, traffic estimates and counters, KV allocation, and output tokens/s. **Intervention:** Reduce KV bytes or context while holding weights fixed, then reduce weight bytes separately. **Alternative:** Attention kernel changes or CPU dispatch.

**Boundary record:** Equal-traffic prediction and observed timing crossover separately. Unequal context lengths require a sum over active requests; the average alone can hide scheduling effects.

### BT-07 — Generation-time migration toward attention/KV cost

**Hypothesis:** Growing context changes the limiting phase during one request.

**Sweep:** Initial context and generated length with fixed active batch. Avoid changing the batch through early stopping when studying this mechanism.

**Observe:** Per-step latency, attention share, live KV, and clocks over time. **Intervention:** Compare against fixed-context diagnostic execution or a supported bounded attention window. **Alternative:** Thermal drift, allocator growth, or changing batch membership.

**Boundary record:** Decode-step/context interval. Report the complete trajectory; an average tokens/s value can conceal the transition.

### BT-08 — Prefill small-shape overhead to efficient compute

**Hypothesis:** More new query tokens increase projection and attention work enough to amortize overhead, before capacity or attention growth becomes limiting.

**Sweep:** New-token count × cached-prefix length, not just total context. Compare chunk sizes for a fixed prompt.

**Observe:** Time to first token, phase time, kernel selection, temporary memory, and repeated prefix work. **Intervention:** Adjust chunking or use supported fused attention. **Alternative:** Data preparation or compile misses.

**Boundary record:** Separate new-query and cached-key coordinates. A long cached prefix with few new tokens is not equivalent to full prefill of the same total length.

### BT-09 — KV capacity to preemption, recomputation, or failure

**Hypothesis:** Admitted context state exceeds available KV capacity or allocator constraints.

**Sweep:** Concurrency and context-length distribution under a fixed memory budget.

**Observe:** Allocated/reserved memory, block occupancy, admission, preemption, recomputation, errors, and useful completed throughput. **Intervention:** Reduce admitted state or KV bytes. **Alternative:** Queueing without capacity pressure.

**Boundary record:** First policy change and first failure separately. A runtime may prevent OOM by reducing admission; that is still an operational boundary.

### BT-10 — Speculation benefit to verification/coordination overhead

**Hypothesis:** Accepted tokens per draft cycle no longer compensate for drafting, verification, and synchronization cost.

**Sweep:** Draft length, acceptance distribution, batch, and context. Preserve target sampling semantics where the method promises equivalence.

**Observe:** Draft/verify time, accepted tokens, wasted work, and complete request latency. **Intervention:** Disable speculation on matched requests. **Alternative:** Changed output distribution or unrelated batching changes.

**Boundary record:** Acceptance- and concurrency-conditioned break-even surface. Draft-token count is not useful-token count.

### BT-11 — Autoregressive versus parallel text generation crossover

**Hypothesis:** A method that reduces serial steps at low concurrency loses its advantage when a competing method uses batching more efficiently.

**Sweep:** Concurrency, output length, and decoding iterations/settings at matched quality requirements.

**Observe:** Prefill-inclusive request latency, useful throughput, device occupancy, and quality. **Intervention:** Compare implementations under the same service objective. **Alternative:** Unequal tuning or exclusion of fixed work.

**Boundary record:** Model/runtime-specific crossover; published diffusion-text examples are starting hypotheses, not a portable concurrency threshold.

### BT-12 — MoE small expert batches to efficient expert compute

**Hypothesis:** Global batching increases tokens per active expert enough to amortize expert weight access and dispatch.

**Sweep:** Global tokens, expert count, top-k, and routing distribution; separate architecture changes from fixed-model serving changes.

**Observe:** Per-expert token histogram, distinct active experts, expert kernel sizes, router time, and skew. **Intervention:** Controlled routing replay for diagnosis, followed by real routing validation. **Alternative:** Aggregate batch growth activates more experts without improving local reuse sufficiently.

**Boundary record:** Per-expert occupancy and imbalance, not only global batch. Synthetic uniform routing must be labeled as a diagnostic workload.

### BT-13 — Expert computation to all-to-all communication

**Hypothesis:** Expert parallelism or smaller per-device work makes dispatch/combine communication critical.

**Sweep:** Devices/nodes, tokens per expert, and expert placement on a fixed model where feasible.

**Observe:** Exposed all-to-all time, payload, stragglers, topology, and expert compute. **Intervention:** Change placement or topology while preserving routing. **Alternative:** Load imbalance or host scheduling.

**Boundary record:** Communication/computation ratio and tail exposure. Aggregate network bandwidth can look healthy while one route or expert controls the step.

### BT-14 — Prefill/decode interference to separation benefit

**Hypothesis:** Avoided co-location interference exceeds KV-transfer and partitioning overhead.

**Sweep:** Prompt/output distributions, arrival rate, and resource split; include chunked co-location as a comparator.

**Observe:** First-token and inter-token distributions, transfer time, idle capacity, and SLO-compliant completions. **Intervention:** Co-locate versus separate on comparable total resources. **Alternative:** Extra hardware or changed admission policy.

**Boundary record:** SLO-feasible surface and total resource cost, including underutilized pools. Faster isolated phases do not prove a better service.

### BT-15 — Stable serving to growing queues

**Hypothesis:** Offered work exceeds sustainable completion capacity under the latency objective.

**Sweep:** Open-loop arrival rate and burstiness with fixed request distributions, long enough to observe backlog behavior.

**Observe:** Intended/actual sends, admissions, completions, backlog, timeouts, and client CPU. **Intervention:** Reduce offered load and independently increase client capacity. **Alternative:** Load-generator saturation.

**Boundary record:** Sustainable-load interval with latency/failure constraints. Retain censored or timed-out requests; dropping them biases latency downward.

## C. Capacity, pipelines, and training

### BT-16 — Device residency to host or storage execution

**Hypothesis:** Peak live state exceeds a memory tier and introduces transfer or slower-tier access.

**Sweep:** Model/state size and available memory; distinguish supported offload from forced failure.

**Observe:** Placement, transfer bytes, page migration where applicable, latency, and host/storage activity. **Intervention:** Restore residency without changing arithmetic if possible. **Alternative:** Runtime fallback or fragmentation.

**Boundary record:** Each tier separately: device→host and host→storage. Report loading, steady state, and completion latency; throughput-oriented offload may be unsuitable for interactive use.

### BT-17 — Hidden transfer to exposed transfer

**Hypothesis:** Transfer duration exceeds available independent compute or buffering capacity.

**Sweep:** Transfer volume, microbatch, prefetch depth, and link placement.

**Observe:** Copy/compute timeline, link utilization, synchronization, and buffer memory. **Intervention:** Adjust prefetch or pinned-buffer policy without changing useful work. **Alternative:** Nominal overlap where operations contend for the same memory bandwidth.

**Boundary record:** Exposed transfer fraction and overlap assumptions. Concurrent timeline bars do not imply zero transfer penalty.

### BT-18 — Training microbatch saturation to activation capacity

**Hypothesis:** Increasing microbatch improves arithmetic efficiency until activations/workspace constrain fit.

**Sweep:** Microbatch and sequence/resolution; keep effective global batch fixed using accumulation where appropriate.

**Observe:** Forward/backward time, peak live memory, accumulation overhead, and numerical behavior. **Intervention:** Activation checkpointing at matched effective batch. **Alternative:** Changed kernel choice or optimizer semantics.

**Boundary record:** Fastest feasible configuration and checkpointing recompute cost. Equal global batch does not make all microbatch configurations computationally equivalent.

### BT-19 — Local compute to exposed gradient communication

**Hypothesis:** Scaling devices or reducing local work exposes collective latency/bandwidth.

**Sweep:** Device count and local microbatch; distinguish strong from weak scaling.

**Observe:** Backward/collective overlap, final communication tail, message sizes, and achieved scaling. **Intervention:** Adjust buckets or topology with the same gradients. **Alternative:** Input pipeline saturation or imbalance.

**Boundary record:** Exposed, not summed, collective time. Include global batch and convergence implications when device count changes.

### BT-20 — Pipeline bubbles to efficient pipelining, then tiny-kernel loss

**Hypothesis:** More microbatches reduce fill/drain overhead but can make individual kernels inefficient.

**Sweep:** Microbatch count and pipeline stages with a controlled effective batch.

**Observe:** Per-stage timeline, idle gaps, imbalance, activation memory, and kernel size. **Intervention:** Change scheduling/interleaving where supported. **Alternative:** Communication or unequal stage work.

**Boundary record:** A potentially nonmonotonic optimum. The ideal bubble formula is a baseline, not a prediction of the full curve.

### BT-21 — Hardware-efficient batch to statistically inefficient batch

**Hypothesis:** More examples per update improve hardware throughput but cease improving time-to-quality.

**Sweep:** Effective batch with appropriate optimizer/hyperparameter tuning; record tuning budget.

**Observe:** Step time, examples/tokens processed, updates, validation quality, and total elapsed training. **Intervention:** Compare matched-quality runs, not fixed-step runs alone. **Alternative:** An undertuned optimizer configuration.

**Boundary record:** Statistical and hardware boundaries separately, with seed variation. This is a coupled training-efficiency study, not a kernel-bottleneck label.

### BT-22 — Accelerator computation to input preparation or storage

**Hypothesis:** Faster device execution or more devices exceed producer throughput.

**Sweep:** Accelerator count/speed, input workers, caching, and augmentation cost.

**Observe:** Device starvation, queue occupancy, CPU time, storage/network reads, and complete epoch time. **Intervention:** Resident synthetic and cached-real diagnostic paths. **Alternative:** Changed data semantics or CPU contention from too many workers.

**Boundary record:** Separate fetch, decode/augmentation, and transfer where supported. State exactly which work diagnostic substitutions remove.

### BT-23 — Compilation overhead to steady-state benefit

**Hypothesis:** Saved execution time amortizes startup only after sufficient repeated calls.

**Sweep:** Invocation count and shape diversity, starting from clearly defined cache states.

**Observe:** Compile/autotune time, graph breaks, cache hits, warm latency, and job completion. **Intervention:** Eager versus compiled execution at equivalent outputs. **Alternative:** Compilation cache already populated in one condition.

**Boundary record:** Break-even count and shape-distribution assumptions. Preserve cold-start costs when evaluating short-lived jobs.

## D. Irregular workloads, vision, and operating state

### BT-24 — Tree/histogram cache fit to memory and synchronization

**Sweep:** Features, bins, depth, active nodes, and threads in controlled slices. **Observe:** Histogram allocation, cache misses, bandwidth, synchronization, and quality. **Intervention:** Change thread placement or cache reuse strategy. **Alternative:** More expensive split search rather than a memory boundary.

**Boundary record:** Dataset and histogram working-set dimensions, library version, and NUMA policy. Report training and inference separately because their access patterns differ.

### BT-25 — Small matrix overhead to factorization efficiency to capacity

**Sweep:** GP covariance size/aspect ratio or batched matrix dimensions. **Observe:** Formation, solve/factorization, iteration count, memory, and error tolerance. **Intervention:** Compare exact and iterative methods at matched accuracy. **Alternative:** Conditioning changes the number of iterations.

**Boundary record:** Multiple boundaries, including algorithm-switch effects. An iterative method's iteration count is a first-class workload variable.

### BT-26 — GNN sampling/feature access to accelerator computation

**Sweep:** Fanout, feature width, degree distribution, and batch. **Observe:** Sampled unique nodes, sampling time, feature gathering, transfers, and aggregation. **Intervention:** Fixed-subgraph replay and resident features as separate diagnostics. **Alternative:** Degree-induced stragglers or changed sampled task.

**Boundary record:** Frontier size and locality distributions, not only original graph size. Revalidate on real sampling after diagnostic isolation.

### BT-27 — Embedding hot-set cache to random-access memory

**Sweep:** Table/hot-set size, skew, pooling length, and independent query concurrency. **Observe:** Cache behavior, unique IDs, bandwidth, dependency stalls, and per-shard load. **Intervention:** Controlled popularity distributions and placement. **Alternative:** Dense-network compute or networking.

**Boundary record:** Distribution-conditioned cache and latency/bandwidth boundaries. Uniform synthetic IDs and production popularity are separate workloads.

### BT-28 — Vision shape efficiency to workspace/activation limits

**Sweep:** Batch, channels, image/volume dimensions, and attention window. **Observe:** Kernel tactics, workspace, activations, latency, and OOM. **Intervention:** Supported tiling or checkpointing with equivalent coverage/quality. **Alternative:** Padding/alignment effects.

**Boundary record:** The first tactic change and capacity failure separately. Include final decoder/output materialization peaks for generative workloads.

### BT-29 — Diffusion denoising to fixed-stage cost

**Sweep:** Actual denoiser evaluations and resolution across valid quality settings. **Observe:** Encoder, denoiser, decoder, scheduler, and transfer times. **Intervention:** Optimize the newly dominant fixed stage. **Alternative:** A different distilled model changes per-step work.

**Boundary record:** Fixed-cost equality and quality-constrained feasible settings. Step reduction alone is not an end-to-end speedup estimate.

### BT-30 — Burst performance to sustained power/thermal regime

**Sweep:** Run duration, cooling/power policy, and concurrent CPU load. **Observe:** Clocks, power, temperatures, throughput, and latency on the same timeline. **Intervention:** Repeat from controlled thermal states and supported power policies. **Alternative:** Cache growth, compilation, or increasing context.

**Boundary record:** Time-to-change and steady-state interval under declared ambient/power conditions. Distinguish measured hardware behavior from thermal simulation.

### BT-31 — Local NUMA access to remote/shared-link contention

**Sweep:** CPU/GPU/NIC affinity and memory placement; then concurrent traffic. **Observe:** Local/remote traffic, link use, host bandwidth, and accelerator stalls. **Intervention:** First-touch allocation and worker pinning. **Alternative:** Different thread count or workload imbalance.

**Boundary record:** Topology-specific placement sensitivity. Preserve device IDs and physical connections in the run record.

### BT-32 — Accelerator fast path to graph partition/fallback

**Sweep:** Operator/shape/precision combinations supported by the runtime. **Observe:** Partition graph, execution device, conversions, transfers, and compilation. **Intervention:** Replace or reshape the triggering operation only if semantics remain acceptable. **Alternative:** Ordinary kernel inefficiency within the accelerator.

**Boundary record:** Exact unsupported condition and software version. Label changed graphs separately; a fallback boundary can disappear after a runtime update.

## Recommended output for every campaign

Produce a two-dimensional regime map where practical, with failed/unreachable points visibly marked. Attach kernel/tactic identity, confidence, and causal status to each region. Show performance and quality together when approximations are involved. Save a compact boundary table containing: transition ID, fixed conditions, swept axes, predicted interval, observed interval, competing explanations, intervention result, uncertainty, and raw artifacts.

The goal is to learn where an explanation stops working. “No transition observed before capacity was exhausted” is a valid and often highly useful outcome.
