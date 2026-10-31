# Bottleneck transitions in machine learning

## Scope and reading guide

Research cutoff: 23 October 2026. This is a focused scoping review and analytical synthesis, not an exhaustive systematic review or a replication study. It follows the broad ML resource compendium and studies one question: **under what conditions does a workload's limiting resource change?**

Read sections 1–4 for the underlying framework; 5–9 for language models and training; 10–13 for classical ML, irregular workloads, vision, and pipelines; 14–16 for hardware and experimental design. The companion [evidence ledger](evidence-ledger.md) records the scope of inspected sources. The [transition atlas](transition-atlas.md) turns the mechanisms into testable cases.

Four kinds of statements are distinguished: **published evidence** from papers or documentation; **analytical derivations** under stated assumptions; **illustrative calculations** using hypothetical inputs; and **proposed experiments** that have not been executed. A source's reported performance is never assumed to transfer directly to another hardware/software configuration.

## 1. The answer in advance: transitions are conditional surfaces

A model is not intrinsically compute-bound or memory-bound. A particular operation, executing a particular shape on a particular implementation and machine, can be limited by a resource. The complete application can simultaneously contain operations limited by different resources. Its end-to-end bottleneck depends on their contributions to the critical path.

Accordingly, a transition is generally a surface in a multidimensional space:

`regime = f(batch, context, model shape, precision, cache state, concurrency, topology, implementation, operating state)`.

A single threshold such as “batch 32” is a slice through that surface. Without the fixed variables, it is not a reusable result. The useful research outcome is a set of conditional boundary models with measured uncertainty, supported by causal interventions.

Three conclusions organize this report:

1. **Resource crossovers and performance knees are different.** A throughput plateau may arise from bandwidth, CPU dispatch, capacity-based admission, or communication—not necessarily exhausted arithmetic throughput.
2. **Feasibility can cut off a predicted crossover.** A device may run out of memory before a theoretical compute-bound batch is reachable.
3. **Optimization usually moves a boundary.** Faster arithmetic exposes input or communication; smaller weights expose KV traffic; fewer denoising steps expose fixed encoder/decoder costs.

There is direct experimental support for the first point: detailed large-batch LLM profiling finds attention bandwidth and CPU gaps behind plateaus in the studied configurations. That limits the common heuristic that larger decode batches necessarily make the whole model compute-bound. [Mind the Memory Gap, sections IV–V](https://arxiv.org/html/2503.08311v1).

## 2. What counts as a bottleneck transition?

### 2.1 Six distinct phenomena

| Type | Definition | Example | Necessary evidence |
|---|---|---|---|
| Resource crossover | Another resource becomes the stronger local constraint | Weight traffic gives way to KV traffic | Component traffic/timing and targeted intervention |
| Saturation knee | More offered parallelism yields little additional throughput | Additional CPU threads stop helping | Throughput curve plus bandwidth/scheduler evidence |
| Capacity cliff | Working set exceeds an allocation/residency boundary | GPU-resident model begins offloading or fails | Peak live/reserved memory and residency trace |
| Implementation discontinuity | Runtime switches kernel, algorithm, layout, or compilation state | New shape selects a different GEMM tactic | Operator/kernel/compiler trace |
| Operational instability | Queue/backlog or contention grows faster than service | Arrival rate exceeds useful service capacity | Arrival, admission, completion, backlog, failure records |
| Temporal transition | Effective resource limits change during a run | Thermal throttling or cache warmup | Time-aligned clocks, temperature, power, cache, and latency |

A quality/convergence transition is related but separate. A larger training batch can remain hardware-efficient while becoming statistically inefficient. Likewise, a faster approximate method may stop satisfying the task. These do not justify relabeling a kernel's hardware bottleneck.

### 2.2 Local, phase, and application bottlenecks

Use three levels in every record:

- **Kernel:** for example, a matrix multiplication or sparse gather.
- **Phase:** for example, one decode iteration containing many kernels and host actions.
- **Application:** for example, a request including queueing, prefill, decoding, and tool calls.

If attention becomes the largest component of a decode step, it does not follow that attention is compute-bound. “Which component dominates?” and “What resource limits that component?” are separate axes.

For sequential stages, times add. For an ideally overlapped pipeline, steady-state cadence approaches the slowest stage. For a general dependency graph, the longest path matters. Improving a kernel outside the critical path can consume engineering effort without reducing application latency.

### 2.3 A causal definition

Operationally, a resource is a limiting factor if a controlled improvement to that resource or a reduction in its demand materially improves the objective while other relevant conditions remain fixed. This is stronger than reading a utilization percentage.

Examples: reduce bytes through a semantics-preserving layout change; pre-stage inputs to eliminate fetch; alter allowed CPU threads; compare supported resident and transferred data; reduce communication without changing useful work. Clock perturbations can be informative but may alter shared power, memory clocks, and thermals, so they are not automatically clean interventions.

## 3. Predictive models, with assumptions exposed

### 3.1 A kernel model with more than two ceilings

The classical roofline compares arithmetic demand with data movement. For workload x, an extended screening model is:

`T_lower(x) = max(F/C, Q_DRAM/B_DRAM, Q_cache/B_cache, Q_link/B_link, N_inst/R_inst, T_dependency)`.

F is arithmetic work; C is an appropriate sustained compute ceiling; Q values are traffic at distinct interfaces; B values are effective bandwidths; N_inst and R_inst describe relevant instruction work and issue throughput. This is a bound, not a sum of measured stage times. Overlap, dependencies, and separate sequential kernels require a schedule model.

Launch/dispatch cost can be added for a simple isolated kernel. It cannot be multiplied by kernel count and blindly added to GPU time if host enqueueing overlaps device execution. Use the timeline to determine exposed dispatch.

The original roofline provides a useful organizing model, while hierarchical profiling distinguishes cache and DRAM traffic. Neither peak FLOPS nor a single bandwidth counter is sufficient to classify every kernel. [Roofline](https://escholarship.org/uc/item/5tz795vq), [Nsight profiling guide](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html).

### 3.2 Ridge point and its movement

Define arithmetic intensity `I = F/Q` for a specified memory boundary and precision. The ridge point is `I* = C/B`. Below that intensity, the bandwidth bound is stronger; above it, the compute bound is stronger, assuming both are achievable.

Increasing compute without increasing bandwidth raises I*: more workloads become relatively bandwidth-constrained. Increasing bandwidth with compute fixed lowers I*: instruction or arithmetic execution may become the next bottleneck. Therefore newer hardware can change a workload's label without any code change.

A 2026 GPU data-processing study provides adjacent evidence relevant to ML preprocessing: its cuDF analysis finds that gains in memory bandwidth can expose instruction-side limitations. It is not a neural-model benchmark and should not be generalized as one. [Over the Memory Wall, Into the Instruction Wall](https://arxiv.org/abs/2608.13696).

### 3.3 Matrix multiplication: an explicit transition

For a simplified `m × k` matrix multiplied by a `k × n` matrix, with each input and output transferred once, element size s, and multiply-add counted as two FLOPs:

`F = 2mkn`

`Q = s(mk + kn + mn)`

`I = 2mkn / [s(mk + kn + mn)]`.

Setting I equal to C/B and solving for m gives:

`m* = (C/B) s k n / [2kn − (C/B)s(k+n)]`.

The denominator must be positive. If it is not, this simplified traffic model has no finite compute crossover as m increases. That is useful: some shapes cannot escape memory sensitivity merely by adding rows. Actual traffic, fused epilogues, accumulator storage, and cache reuse change the estimate.

When the weight matrix dominates traffic and activation traffic is negligible, `I ≈ 2m/s`. The approximate threshold is then `m* ≈ sC/(2B)`. This is a **projection-layer threshold**, not an end-to-end LLM threshold.

Shape-specific hardware efficiency must be calibrated. Tile and wave quantization can create abrupt performance changes even when the FLOP count changes smoothly. NVIDIA's matrix-multiplication guide documents this phenomenon with a controlled A100 example. [Matrix multiplication guide](https://docs.nvidia.com/deeplearning/performance/dl-performance-matrix-multiplication/index.html).

### 3.4 Memory latency versus memory bandwidth

Low arithmetic intensity does not prove that peak memory bandwidth is reachable. With N independent outstanding requests, request payload q, and effective round-trip latency L, a useful approximation is:

`attainable traffic rate <= min(B_peak, Nq/L)`.

Consequently, `N_required ≈ B_peak L/q` gives an order-of-magnitude concurrency requirement. Dependent pointer chasing, scattered graph accesses, tree traversal, and narrow embedding lookup may provide too little independent work. Increasing batch or query count can move them from latency-limited to bandwidth-limited execution without any compute crossover.

Illustration: with hypothetical 100 GB/s bandwidth, 100 ns latency, and 64-byte requests, roughly 157 outstanding requests are needed to sustain that rate under the ideal model. Real memory controllers, transactions, translation, coalescing, and cache behavior complicate the estimate. This is an analytical example, not a CPU specification.

### 3.5 Capacity is a feasibility constraint

Define the live working set as:

`M_live = weights + gradients + optimizer + activations + KV/state + workspaces + buffers + runtime overhead`.

Feasibility requires that the peak over the actual execution schedule fit the usable allocation. Usable allocation is smaller than physical memory if the OS, display, other processes, fragmentation, or runtime reservations consume part of it. Reserved memory and allocated tensor memory answer different questions.

Crossing capacity may produce OOM, explicit offload, managed migration, cache eviction/recomputation, smaller admitted batches, or a lower-workspace kernel. These outcomes have different transition shapes. Never model them all as a smooth slower-memory extension.

## 4. How to locate and validate a boundary

### 4.1 Prediction, bracket, refinement, intervention

First calculate a rough boundary or choose a broad logarithmic sweep. Run enough points on both sides to identify a bracket. Refine the bracket with additional points; use geometric rather than arithmetic spacing when the variable spans orders of magnitude.

Do not use binary search on runtime itself unless monotonicity is established. Kernel changes, thermal controls, caches, and batch scheduling can create multiple crossings or reversals. For capacity, binary search is useful only after fixing the allocation policy and checking that failures are reproducible in fresh processes.

Then collect targeted profiles below, near, and above the boundary, followed by an intervention that distinguishes rival explanations. For instance, a batch plateau can be tested by varying context at fixed weights, changing CPU dispatch cost, and inspecting attention traffic separately from GEMM performance.

### 4.2 Report a transition interval

A boundary should be stored as an interval, not an unjustifiably precise integer. Record the last confirmed point in regime A and first confirmed point in regime B, the model-estimated crossing, uncertainty, and any co-limited region between them.

One proposed labeling policy is to call a regime “dominant” only when estimated exposed service demand exceeds the next-largest demand by a declared margin, such as 20%, with supporting intervention evidence. That margin is a reporting choice, not a physical constant or published standard. If evidence overlaps, label the result mixed or unresolved.

### 4.3 Useful dimensionless coordinates

| Coordinate | Meaning | Why it helps |
|---|---|---|
| `I / I*` | Arithmetic intensity relative to compute/bandwidth balance | Compares shape regimes across hardware |
| `M_peak / M_usable` | Memory pressure | Separates feasible surfaces from impossible regions |
| `Q_KV / Q_weights` | Decode traffic composition | Distinguishes two bandwidth regimes |
| `T_transfer / T_compute` | Transfer pressure | Predicts value and limits of overlap |
| `T_collective / T_local_compute` | Distributed communication pressure | Exposes strong-scaling crossover |
| `arrival_rate / service_capacity` | Offered load relative to capacity | Locates queueing instability |
| `N_outstanding / N_required` | Memory concurrency sufficiency | Separates latency from bandwidth limits |
| `M_hotset / M_cache_effective` | Cache pressure | Explains residency-dependent performance |

These are diagnostic coordinates. They do not establish invariance across implementations: change the kernel, layout, or scheduling policy and the numerator or denominator may change.

## 5. Dense autoregressive inference: multiple transitions within decode

### 5.1 Weight traffic to KV traffic

For ordinary full-context attention with L layers, h_kv KV heads, head dimension d, element size s_kv, batch b, and equal context length S:

`Q_KV ≈ 2 L b S h_kv d s_kv` bytes per decode step.

Assume each relevant weight is streamed once per step, with total weight traffic W. Equating weight and KV traffic gives:

`b_WK ≈ W / (2 L S h_kv d s_kv)`.

This is a **traffic-composition crossover**, not proof that the two components have equal time: they may achieve different bandwidth, have different caches, or use different kernels. KV writes and other traffic also remain. For unequal request lengths, replace bS by the sum of cached lengths actually read.

Weight quantization lowers W and therefore lowers b_WK if KV format is unchanged. KV compression raises b_WK. Compressing both by the same factor leaves this idealized ratio unchanged while improving capacity. This deduction explains why an optimization can expose another bottleneck without making the workload compute-bound.

The calculation is for conventional KV attention. Sliding windows, prefix sharing, compression, latent attention, and tensor-parallel replication require their actual layouts and access patterns. The roofline-oriented LLM literature provides the motivation for tracking these components separately. [LLM Inference Unveiled](https://arxiv.org/html/2402.16363v4).

### 5.2 Worked 8B-class example: the boundary may be unreachable

Assume a hypothetical dense model with 8 billion parameters, 32 layers, 8 KV heads, head dimension 128, BF16 KV, and 16 GiB of usable accelerator memory. Reserve 2 GiB for non-weight/non-KV runtime overhead. Weight storage is either ideal BF16 (16 billion bytes) or ideal 4-bit (4 billion bytes); metadata is deliberately omitted.

For this architecture, KV payload is 128 KiB per cached token per sequence. At 8,192 tokens that is 1 GiB per sequence; at 32,768 it is 4 GiB.

| Weight format | Weight payload | Context | Equal-traffic batch b_WK | Ideal capacity-limited batch |
|---|---:|---:|---:|---:|
| BF16 | 14.90 GiB | 8,192 | 14.90 | 0 with the stated overhead |
| 4-bit | 3.73 GiB | 8,192 | 3.73 | 10 |
| 4-bit | 3.73 GiB | 32,768 | 0.93 | 2 |

Interpretation: the BF16 configuration cannot satisfy even the assumed runtime reservation. Quantization makes it feasible. At 8K context the nominal traffic crossover is around four live sequences; at 32K even one sequence reads more KV payload than weight payload. Actual attainable batches can be lower because of metadata, block allocation, workspaces, and implementation choices.

Now assume hypothetical sustained projection compute of 100 TFLOP/s and bandwidth of 500 GB/s. The simple weight-dominated BF16 projection threshold is about 200 rows/tokens per operation; at ideal 4-bit weight traffic and the same assumed compute ceiling it is about 50. Neither is reachable in the 8K/16-GiB example above. This does **not** predict the real quantized compute ceiling—it deliberately holds it fixed to expose the competing constraints.

The [analytical examples](analytical-examples.json) reproduce these numbers. They are not a benchmark of an actual 8B checkpoint or product.

### 5.3 Why attention may remain bandwidth-sensitive as batch grows

For one-token conventional decode, a rough attention work count is `4 L b S h_q d`, excluding softmax and masking. With KV reads as above:

`I_attention ≈ 2 h_q / (h_kv s_kv)`.

Batch and context cancel in this simplified expression. Thus batching can improve the projections' weight reuse without similarly improving attention's intrinsic KV reuse. For BF16 MHA the estimate is about one FLOP/byte; GQA can improve reuse if the implementation actually shares KV loads across query heads.

That algebra predicts a possible sequence: weight-bandwidth pressure → improved projection utilization → KV-bandwidth pressure. It does not guarantee the sequence, because real kernels have partitioning, reduction, occupancy, and caching costs. Large-batch profiling provides an empirical example of this type of behavior, not a universal law for all architectures. [Mind the Memory Gap](https://arxiv.org/html/2503.08311v1).

### 5.4 Context growth creates a transition inside one response

For one request with prompt S0 and T generated tokens, total full-context KV reads scale approximately as:

`k × [T S0 + T(T−1)/2]`, where `k = 2 L h_kv d s_kv`.

Weight reads, under the simple streaming assumption, scale as TW. Therefore a long response can begin weight-dominated and end KV-dominated even with batch fixed. The instantaneous crossover is near `S = W/k`, provided the memory capacity allows reaching it.

Report latency against current cached length, not just average token/s for the entire response. In continuous batching, sequence completions and admissions also change b, so trace both active sequence count and total live KV tokens.

### 5.5 Prefill is not one regime either

A long dense prefill exposes many query positions and often makes projection GEMMs efficient. Short prompts, tiny models, short incremental prefills over a long cached prefix, or high launch overhead need not behave that way.

Exact dense attention has a quadratic sequence-interaction term. Memory-efficient attention changes intermediate storage and I/O, not that arithmetic order. With sufficiently long context, attention can take a larger share of prefill than MLP/projection work. Kernel work partitioning creates additional occupancy transitions. [FlashAttention](https://arxiv.org/abs/2205.14135), [FlashAttention-2](https://arxiv.org/abs/2307.08691).

The diagnostic grid needs two axes: **new query tokens** and **existing cached tokens**. A label of “prefill” alone hides the difference between 8K new tokens with no prefix and 16 new tokens attending to a 128K prefix. Compare their actual kernel shapes.

## 6. Architecture changes can invalidate the boundary model

### 6.1 GQA, MQA, sliding windows, and latent attention

Reducing KV heads changes capacity and traffic but not necessarily all compute. A sliding window caps some layer histories; hybrid local/global layers produce a weighted sum of different context-dependent demands. Prefix sharing can reduce storage without eliminating every request's attention work.

Multi-head latent attention changes the representation and computation, so ordinary KV-head formulas may mislead. A 2026 revision of a systems paper argues that MLA can raise attention arithmetic intensity substantially and move emphasis toward interconnect and expert balance. Its conclusion is architecture- and mapping-dependent. [Rethinking LLM Inference Bottlenecks](https://arxiv.org/abs/2507.15465).

For each architecture, inspect stored tensors and executed operations. Separate compressed state, expanded temporary state, query projection, attention, and output projection. “Same context length” is not “same memory traffic.”

### 6.2 State-space and hybrid models

A recurrent/state-space decode state may avoid linear KV growth, changing the context axis of the transition map. That does not remove weight bandwidth, scan/recurrence kernels, state updates, or dispatch. Prefill and training use different parallel algorithms from one-step recurrent inference.

The correct comparison is conditional: streaming-state bytes and per-step execution versus task quality at the required history, with hybrid attention layers accounted for separately. It is not enough to compare nominal maximum context. [Mamba](https://arxiv.org/abs/2312.00752).

### 6.3 Speculation and block generation

Speculative decoding adds a draft phase and a target verification phase. Let one target baseline step cost t0, a proposal cost t_d, verification cost t_v, and the expected accepted progress be a tokens. A screening condition for benefit is:

`a × t0 > t_d + t_v + exposed synchronization`.

This inequality shifts with context, acceptance, draft size, batch, and device. Verification may use compute more efficiently but also perform rejected work. At high concurrency the baseline already amortizes weights, so the relative gain can shrink. Preserve the exact sampling/verification semantics when claiming unchanged output distribution. [Speculative decoding](https://arxiv.org/abs/2211.17192).

Diffusion text makes a stronger architectural change. The DiffusionGemma report contains a useful concurrency reversal: at FP8 on one H100, its tested low-batch decoding advantage gives way to an autoregressive aggregate-throughput advantage around 32 concurrent requests in its comparison. It notes limited tuning for higher batches, and headline TPS excludes prefill. Treat this as a boundary in one system, not a universal concurrency threshold. [DiffusionGemma, section 6](https://arxiv.org/html/2608.00146v1).

## 7. MoE: occupancy, expert reuse, and communication

### 7.1 Total batch is not per-expert batch

For E experts and top-k routing, if assignments are uniform, mean tokens per expert are approximately `b_e = bk/E`. Even a substantial global batch may produce tiny expert GEMMs.

A weight-dominated expert projection has intensity approximately proportional to b_e. Therefore its compute crossover scales with E/k relative to a dense layer under comparable dimensions and precision. This is only an average: individual experts can be empty, cold, overloaded, or differently placed.

JANUS investigates these differing attention/expert requirements and tests separate resource pools on a multi-node H100 cluster. Its deployment cannot be treated as evidence that disaggregation helps a two-device PCIe workstation. [JANUS](https://arxiv.org/html/2512.13525v4).

### 7.2 Distinct activated experts change the weight traffic

Under independent token choices of k distinct experts uniformly from E, the expected distinct expert count for b tokens is:

`E_active ≈ E × [1 − (1 − k/E)^b]`.

This is an analytical occupancy model, not a measured routing distribution. With 64 experts and top-2 routing, expected active experts are 2 at batch 1, about 14.36 at batch 8, about 40.83 at batch 32, and about 55.61 at batch 64.

As b increases, expert traffic initially grows because more experts are touched. Once most are active, additional tokens increasingly reuse already-required expert weights. Correlation and skew can move this transition dramatically. Track the union of experts touched per layer/step, not just active parameters per token.

Sparsity-aware measurement is a central concern of MoE-CAP; its canonical arXiv record is 2412.07067. A duplicate record found during research is withdrawn as a duplicate, so it should not be counted as an independent study. [MoE-CAP](https://arxiv.org/abs/2412.07067).

### 7.3 From local expert work to communication and imbalance

Expert parallelism distributes weights but transports token activations. A rough payload scales with tokens × routed experts × hidden dimension × activation bytes, with dispatch and return plus protocol overhead. The actual route topology matters: same device, same node, and remote node are different paths.

More devices may improve aggregate weight bandwidth while reducing local tokens per expert and increasing communication. More global batch may improve expert GEMMs while increasing hot-expert stragglers or network load. Measure per-rank completion and exposed communication rather than assuming perfect overlap.

The MoE map therefore needs at least batch, context, expert placement, routing distribution, and device count. A useful progression to test is launch-limited expert kernels → expert-weight bandwidth → better reuse → communication or hot-expert saturation. Not every system traverses every stage.

### 7.4 CPU/GPU hybrid execution

Offloading expert storage and executing experts on CPU is different from transferring every missing expert to GPU. The winning approach depends on host bandwidth, CPU vector support, cache hit rate, transfer cost, and expert reuse.

KTransformers evaluates hybrid MoE execution on a large dual-socket host with server and consumer GPUs, illustrating that CPU memory and NUMA topology belong in the model. This is not equivalent to a laptop CPU with a small shared power budget. [KTransformers, SOSP 2025](https://madsys.cs.tsinghua.edu.cn/publication/ktransformers-unleashing-the-full-potential-of-cpu/gpu-hybrid-inference-for-moe-models/SOSP25-chen.pdf).

## 8. Memory pressure: quantization, offload, and sharding cliffs

### 8.1 A small memory saving can cause a large speed change

Consider a model just above a residency limit. Reducing its footprint enough to fit can eliminate repeated transfers. The speedup can be much larger than the fractional reduction in bytes. Conversely, slightly increasing context or runtime workspace can trigger a disproportionate slowdown or failure.

This is a regime change, not evidence that throughput scales linearly with parameter compression. Report the residency state on both sides. Also distinguish memory reclaimed for larger batch from direct kernel acceleration.

### 8.2 When transfer becomes exposed

For transfer size Q_link and effective link bandwidth B_link, `t_link >= Q_link/B_link` plus startup/latency. It can be hidden only when the schedule exposes enough independent compute and buffering. A useful screening ratio is `rho_link = t_link/t_compute`.

At rho_link > 1, that transfer path cannot be fully hidden behind the assumed compute interval. At rho_link < 1, hiding is possible but not guaranteed: dependencies, stream scheduling, limited buffers, and shared bandwidth can prevent it. Sequential layer dependencies are particularly important.

Illustration: transferring 1 GiB at hypothetical sustained 25 GB/s costs at least about 42.95 ms. A 10 ms compute stage cannot conceal all of it. On a 200 GB/s link the payload time falls to about 5.37 ms, but latency and scheduling remain. These are calculations, not product measurements.

### 8.3 Batching can rescue throughput without rescuing latency

Reuse a transferred weight block across more requests and amortized bytes per output token may fall. That can make an offloaded system productive for offline batches even if one user's latency remains poor. FlexGen explicitly targets throughput-oriented offload, and its experiments include changes between GPU, host, and disk residency. [FlexGen](https://proceedings.mlr.press/v202/sheng23a/sheng23a.pdf).

Record request latency, batch completion time, and aggregate token throughput separately. A large effective block batch should not be compared with a fully resident interactive server using only token/s.

### 8.4 Sharding can produce superlinear improvements

Adding a device can eliminate an offload tier or allow a more efficient batch. Speedup greater than device count is then possible relative to the constrained baseline. It does not mean arithmetic scales superlinearly in the same regime.

Separate **within-regime scaling** from **cross-regime scaling**. Report whether state placement, local batch, cache residency, or kernel selection changed. ZeRO-Infinity provides a historical example of heterogeneous memory management intended to cross capacity limits, but its cluster results are not a local-machine forecast. [ZeRO-Infinity](https://arxiv.org/abs/2104.07857).

## 9. Training: three batch boundaries and distributed transitions

### 9.1 Hardware saturation, capacity, and statistical critical batch

Training has at least three distinct batch limits:

1. The local microbatch needed for efficient kernels.
2. The largest feasible microbatch given activations and workspaces.
3. The global batch beyond which extra samples per update yield diminishing statistical returns.

Gradient accumulation can raise global batch while keeping the local kernel shape unchanged. Data parallelism can also increase global batch without increasing local microbatch. Therefore a global batch number cannot predict local hardware utilization.

The critical-batch study in ICLR 2025 tests 85M–1.2B autoregressive models on C4 and reports stronger dependence on data scale than model scale in its experiments. It is a statistical efficiency result, not a GPU occupancy threshold. [How Does Critical Batch Size Scale?](https://arxiv.org/abs/2410.21676).

A recent October 2026 preprint further reports optimizer ranking changes across batch sizes despite tuning. This strengthens the need to preserve time-to-quality as a distinct outcome when changing batch. [The Best Optimizer Depends on Batch Size](https://arxiv.org/abs/2610.08975).

### 9.2 Activation memory to recomputation

As microbatch, resolution, or context grows, activations can dominate storage. Checkpointing reduces retained activations but adds recomputation. If the saved memory permits a substantially more efficient microbatch, total throughput may improve; if kernels were already efficient, recomputation may simply slow the job.

The transition criterion is not just “checkpointing saves memory.” Compare new total step time and useful examples/tokens per step, with effective batch and learning behavior controlled. Include changed workspace selection and compiler behavior. PyTorch's guidance documents the memory/recomputation tradeoff. [PyTorch tuning guide](https://docs.pytorch.org/tutorials/recipes/recipes/tuning_guide).

### 9.3 Data parallelism: compute to exposed collective work

Under fixed global work and n devices, local compute often decreases approximately as 1/n until shape efficiency deteriorates. Gradient synchronization does not necessarily decrease similarly.

For an idealized ring all-reduce of G bytes per rank:

`t_allreduce ≈ 2(n−1) alpha + 2(n−1)G/(n B_net)`.

Alpha is per-step latency, B_net an effective payload bandwidth; the expression omits reduction compute, topology contention, and implementation choices. It is a screening model, not an NCCL guarantee. Large messages tend toward bandwidth cost; small messages expose latency.

The bottleneck crossover occurs when **exposed**, not total, collective time becomes comparable to useful compute. Bucket scheduling and overlap matter. If the last gradient arrives late, its communication tail may dominate even when most earlier traffic overlapped.

### 9.4 Tensor and pipeline parallelism

Tensor parallelism introduces collectives inside layers. For small inference batches, latency can dominate frequent exchanges; for large tensors, bandwidth matters. Increasing shard count can improve fit and reduce local arithmetic while worsening communication-to-compute ratio.

For p balanced pipeline stages and m microbatches under a simplified fill/drain schedule, idealized efficiency is approximately `m/(m+p−1)`. Raising m reduces bubbles but can shrink each microbatch enough to hurt kernel efficiency, or increase scheduling/state overhead. Real schedules, stage imbalance, forward/backward asymmetry, and interleaving require measured timelines.

GPipe and Megatron-LM provide primary evidence that pipeline schedules and combinations of parallelism change scaling behavior. The boundary is a property of the schedule and topology, not simply GPU count. [GPipe](https://arxiv.org/abs/1811.06965), [Megatron-LM](https://arxiv.org/abs/2104.04473).

### 9.5 Optimizer and checkpoint overhead after acceleration

Faster forward/backward kernels can expose optimizer state updates, validation, checkpoint serialization, and data preparation. These phases can have different precision and bandwidth needs. Record amortized checkpoint time over its interval and visible pauses separately.

For a campaign, optimizing step time can leave total time-to-quality unchanged if convergence, validation, or tuning dominates. Keep the hardware transition map and the learning-efficiency map side by side.

## 10. Classical ML: cache capacity, irregularity, and algorithmic changes

### 10.1 Trees and histogram boosting

Tree workloads illustrate why FLOP counts alone are insufficient. Training combines data scans, binning, histogram accumulation, split search, and partitioning. Inference traverses conditional paths and accesses feature values and node metadata. The limiting resource can therefore change without any change in model parameter count.

For histogram training, a useful first approximation to histogram storage is `active nodes × features × bins × bytes per bin statistic`. Implementations may reuse or subtract histograms, partition features, compress data, or retain only a subset. Measure the actual allocation. Increasing depth, feature count, or bins can move a working set from cache to DRAM, or exhaust accelerator memory. Each dimension also changes computation, so a timing jump is not by itself evidence of a cache boundary.

On CPUs, adding threads can initially hide latency and increase memory-level parallelism, then saturate a shared cache, memory controller, or synchronization point. Adding a second socket can provide additional bandwidth but introduce remote memory accesses. Pinning workers and controlling first-touch placement are necessary to distinguish those effects.

A GPU can become advantageous only after enough useful work amortizes transfer, setup, and launch costs. In the simplest one-shot comparison:

`T_GPU = T_setup + T_transfer + N / R_GPU`; `T_CPU = N / R_CPU`.

If the rates are approximately constant and `R_GPU > R_CPU`, the crossover is

`N* = (T_setup + T_transfer) / (1/R_CPU − 1/R_GPU)`.

This equation is local: transfer often scales with N, throughput depends on shape, and repeated training or inference may reuse resident data. Compare both one-shot and already-resident scenarios. The original XGBoost work treats sparsity, cache access, and out-of-core execution as system concerns. Current external-memory documentation describes additional host/disk boundaries; these are implementation-specific transitions, not properties shared by all boosting libraries. [XGBoost paper](https://arxiv.org/abs/1603.02754), [external-memory documentation](https://xgboost.readthedocs.io/en/stable/tutorials/external_memory.html).

For tree inference, sweep batch, tree count, depth distribution, and feature layout independently where possible. A large batch may improve traversal scheduling while increasing input traffic; irregular paths can remain latency- or instruction-limited even when total DRAM bandwidth is modest. Preserve prediction quality when comparing shallower trees, compressed representations, or approximate traversal.

### 10.2 Gaussian processes and matrix methods

Dense exact Gaussian-process training often includes an O(n²) covariance representation and O(n³) factorization. Small problems can be dominated by framework and dispatch overhead; larger factorizations can use dense arithmetic efficiently; larger still can exceed capacity. The first boundary is implementation overhead, the second may be arithmetic efficiency, and the last is feasibility.

Iterative alternatives change the question. A matrix-vector or matrix-matrix method can avoid a dense factorization, but cost depends on iteration count, preconditioner, conditioning, and tolerance. For a dense kernel matrix, repeated application can still involve O(n²) work per iteration; structured kernels can alter that cost. Compare time **to the same numerical or predictive tolerance**, not just time per iteration. GPyTorch's BBMM formulation is evidence for this algorithmic redesign, rather than a universal claim that every GP becomes quadratic. [GPyTorch](https://arxiv.org/abs/1809.11165).

The recent LightGP preprint reports advantages for particular small-to-medium exact GP cases and a narrowing gap at larger sizes. It is useful as a hypothesis that dispatch and implementation overhead matter at small n; it does not establish a portable CPU/GPU crossover. [LightGP](https://arxiv.org/abs/2605.17898).

The same experimental discipline applies to linear algebra, PCA, and SVD: distinguish matrix formation, factorization, iterative passes, convergence, and output materialization. Vary aspect ratio as well as element count. A tall-skinny matrix, square matrix, and batched set of small matrices with similar FLOPs need not encounter the same limits. Approximate algorithms must be compared at matched reconstruction error or downstream quality.

### 10.3 Retrieval and vector search

Exact dense search can change from dispatch-limited to bandwidth- or compute-limited as query batch and corpus size increase. Approximate graph search introduces irregular accesses, branch behavior, and dependent traversal. Compression can make the index fit in a faster memory tier while adding decoding or distance-computation overhead.

The relevant transition coordinates include corpus bytes relative to cache/RAM/VRAM, query batch, vector dimension, visited candidates, and target recall. A faster configuration at lower recall is a quality tradeoff. A useful boundary map fixes recall and records the work needed to maintain it as corpus size or data distribution changes.

## 11. Graphs and recommendation: latency can matter more than aggregate bandwidth

### 11.1 Graph pipelines have multiple producers and consumers

For sampled GNN training, the path may include neighbor sampling, feature gathering, graph construction, host-to-device transfer, sparse aggregation, dense transformations, and backward propagation. Reducing dense matrix time can expose the sampler; accelerating sampling can expose feature traffic; increasing fanout can shift the limit again.

Fanout is a particularly important boundary variable because successive hops can expand the sampled frontier rapidly, although deduplication and graph structure modify that growth. Equal node and edge counts do not guarantee equal locality. Degree distribution, feature width, neighbor overlap, and ordering affect cache reuse and load imbalance.

SALIENT demonstrates the importance of CPU sampling and pipelined transfer in its studied GraphSAGE settings. A separate GNN characterization examines edge-related computation and sampling costs across several architectures. Together these support instrumenting the complete pipeline; they do not imply that sampling dominates every GNN. [SALIENT](https://arxiv.org/abs/2110.08450), [GNN bottleneck characterization](https://www.sciencedirect.com/science/article/pii/S0925231221003659).

Useful interventions include replaying a fixed sampled subgraph, keeping features resident, replacing sampling with a precomputed schedule, and varying feature placement. These are diagnostic experiments. Report that they change the workload and use them to explain the production run, rather than presenting their speed as an equivalent end-to-end result.

### 11.2 Embedding tables: cache, parallelism, and skew

Recommendation models can combine sparse embedding lookups and dense networks. Large tables with irregular lookups may be limited by dependent accesses or insufficient outstanding requests before reaching peak memory bandwidth. More concurrency may hide that latency until bandwidth saturates. Increasing the table size or reducing popularity skew can then destroy cache effectiveness.

Distinguish total table size from **active hot-set size**. Two datasets with identical dimensions and lookup counts can have very different effective traffic. Measure unique IDs, popularity distribution, reuse distance, pooling length, and cross-request overlap. Report whether the cache was warmed with the same distribution as the measured workload.

Sharding tables introduces network traffic, load imbalance, and pooling placement choices. An uneven hot table can dominate one device while aggregate utilization appears low. Quantization may help capacity and traffic, then expose conversion or dense stages. The DLRM architecture is a useful reference for sparse/dense interaction, while newer attention-based recommendation architectures require additional attention and sequence-length axes. [DLRM](https://arxiv.org/abs/1906.00091), [HSTU characterization](https://ieeexplore.ieee.org/abstract/document/10908052/).

### 11.3 An instruction-limited regime must remain a candidate

Some irregular operators issue many addressing, branching, packing, or metadata instructions per useful byte or arithmetic operation. Neither low FLOP utilization nor low DRAM utilization identifies the limiter. Examine instruction throughput, dependency stalls, occupancy, and memory-level parallelism.

Recent GPU dataframe research explicitly studies a transition beyond a simple memory-wall explanation. Its workload is adjacent to ML preprocessing, not direct proof about neural-network kernels. It motivates including an instruction/dependency hypothesis in the catalogue and testing it with suitable counters. [Over the Memory Wall Into the Instruction Wall](https://arxiv.org/abs/2608.13696).

## 12. Vision and diffusion: shape changes are not just larger versions of the same workload

### 12.1 Convolutions and attention

In convolution, effective GEMM dimensions depend on batch, channels, filters, and spatial extent. Increasing resolution or batch can improve occupancy and reuse, yet also increase activations and workspace. Channel alignment and library algorithm selection can produce discontinuities that a smooth FLOP model misses. Depthwise convolutions often have much less arithmetic reuse than dense convolutions; a network can alternate between regimes layer by layer. [NVIDIA convolution performance guide](https://docs.nvidia.com/deeplearning/performance/dl-performance-convolutional/index.html).

For image attention with fixed patch size, increasing linear image dimension increases token count approximately quadratically. Global dense attention's score computation then grows quadratically in tokens, potentially quartically in linear resolution. Windowed attention, changed patch size, sparsity, and architectural details alter this relationship. Therefore record tokenization and attention pattern alongside image resolution.

A resolution sweep should trace both selected kernels and peak live memory. A sudden slowdown may be a workspace-constrained algorithm change before any allocation failure. Another machine with more memory may select a different tactic and cross the boundary at a different shape despite similar compute throughput.

### 12.2 Few-step diffusion exposes fixed work

A useful latency decomposition is

`T_request = T_fixed + N_steps × T_denoise + T_other(N_steps)`.

For a first-order model with negligible final term, fixed work becomes larger than denoising when `N_steps < T_fixed/T_denoise`. Text encoding, image encoding/decoding, transfer, and framework overhead can therefore become dominant after reducing sampling steps. This is an Amdahl effect, not evidence that the denoiser optimization failed.

For example, hypothetical fixed work of 80 ms and denoising of 20 ms per step yields 880 ms at 40 steps, 160 ms at 4 steps, and 100 ms at 1 step. A 40-fold reduction in steps yields only an 8.8-fold reduction in total time. The example assumes unchanged per-step time and acceptable output quality; neither assumption is guaranteed for real distilled models.

Classifier-free guidance implementations, batching of conditional/unconditional passes, resolution, and precision can move both terms. Record actual denoiser evaluations rather than relying only on a user-facing step count. Compare image quality or task suitability explicitly.

### 12.3 Video and 3D workloads

Video length, spatial resolution, and attention pattern interact. Full spatiotemporal attention can have steep token-dependent compute and memory growth, while factorized or local attention changes the scaling. VAE decoding can become a separate memory peak. A system may finish denoising but fail during final decoding, so a denoiser-only capacity estimate is insufficient.

For 3D convolution or volumetric segmentation, activation volume grows with depth × height × width. Patch-based execution can restore feasibility at the cost of overlap, repeated work, and output stitching. Treat that as a new execution regime and report both total volume throughput and per-patch timing. Compare equivalent coverage and segmentation quality.

## 13. Application pipelines, compilation, and queueing

### 13.1 Overlap determines whether a stage is exposed

For fully serial stages, total time is their sum. For a well-pipelined steady-state stream with sufficient buffering, throughput is limited approximately by the slowest stage. Startup, drain, dependencies, shared resources, and backpressure make the real result lie outside a naive single-stage interpretation.

An illustrative producer/consumer model has input preparation time `t_in` and accelerator service time `t_gpu`. Perfect overlap gives steady-state interval `max(t_in,t_gpu)`. Halving `t_gpu` changes nothing once `t_in` is larger. However, increasing input workers can steal CPU or memory bandwidth from the runtime, so interventions are not always independent.

The data-stall literature uses synthetic/resident, cached, and storage-dependent data paths to distinguish ingestion limits. Those comparisons are useful diagnostics, but changing augmentation, cache state, or data distribution can change the work itself. Keep a reference production run and explicitly document each substitution. [Analyzing and Mitigating Data Stalls in DNN Training](https://www.vldb.org/pvldb/vol14/p771-mohan.pdf).

### 13.2 Cold start, compilation, and amortization

Compilation and autotuning can make a faster steady-state implementation slower for short jobs. If a compiled path adds startup cost `C_compile` and saves `delta_t` per repeated execution, its simple break-even count is `N > C_compile/delta_t`. Include graph capture, model loading, cache population, and kernel compilation separately where observable.

Dynamic shapes can repeatedly invalidate that amortization. A workload with one repeated shape differs from a production stream with many shapes even if average batch and token counts match. Record distinct shape count, recompilations, graph breaks, and cache hits. Report cold-start latency, warm latency, and complete job duration; none substitutes for the others. [PyTorch performance tuning guidance](https://docs.pytorch.org/tutorials/recipes/recipes/tuning_guide).

### 13.3 Service saturation is not a hardware roofline

For a stable queue, Little's law relates average in-system requests L, arrival rate lambda, and average time W: `L = lambda W`. This is an accounting relation under appropriate steady-state conditions. It does not identify the bottleneck or guarantee stability.

The illustrative M/M/1 formula `W = 1/(mu−lambda)` shows why delay can rise sharply near utilization `rho=lambda/mu=1`. It assumes Poisson arrivals, exponential independent service times, and a single stationary server. A continuously batched LLM violates important parts of this model: service depends on batch, context, scheduler, cache, and co-running phases. Use it for intuition, not production capacity prediction.

In LLM serving, increasing arrivals can increase batching efficiency while also increasing queueing and live KV state. More live state can trigger admission limits, preemption, or recomputation; these reduce useful service and further increase queues. The boundary may therefore be a coupled feedback effect rather than one fixed tokens/s ceiling.

Measure offered, admitted, and completed load separately. Record time to first token, inter-token latency distribution, request completion latency, achieved throughput, failures, preemptions, and backlog growth. A stable throughput number with an ever-growing queue is not a sustainable service result.

Recent queueing work models prefill/decode using overhead, token compute, and KV costs, with validation in bounded load regimes. It is evidence for conditional analytical models, not permission to extrapolate mean-error results to overload tails. [Queueing model preprint](https://arxiv.org/abs/2609.20957).

### 13.4 The load generator can be the apparent bottleneck

Client tokenization, Python scheduling, connection limits, streaming parsing, or response collection can cap offered load. If server utilization and throughput flatten together with client CPU saturation, investigate the client before concluding that the server is full. Recent benchmarking research documents this failure mode in LLM clients. [Client-side benchmarking bias study](https://arxiv.org/abs/2605.24217).

Use an independent timestamped arrival schedule where appropriate; distinguish open-loop from closed-loop tests. Closed-loop clients naturally reduce arrival rate when responses slow and can hide overload. Record intended and actual send times. Validate a suspected client limit by increasing client capacity or using a second generator while holding the server configuration fixed.

### 13.5 Prefill/decode co-location and separation

Prefill bursts and decode iterations can interfere through shared scheduling, compute, bandwidth, and memory. Chunking prefill can reduce interruptions but changes scheduling overhead and shape efficiency. Separating phases can reduce interference while introducing KV transfer and partitioning costs. DistServe and Sarathi-Serve study different ways to manage these interactions. Their improvements are conditional on workload and service objectives. [DistServe](https://arxiv.org/abs/2401.09670), [Sarathi-Serve](https://arxiv.org/abs/2403.02310).

The relevant boundary is where the interference avoided exceeds transfer, idle capacity, and coordination introduced. Measure useful completions meeting both first-token and token-stream objectives, not simply aggregate tokens/s. Prefix sharing and request routing can alter the boundary by changing both cache reuse and transfer volume.

## 14. How hardware changes the transition map

### 14.1 Compare resource ratios and reachable regions

Higher compute throughput does not uniformly move a system into a better regime. If compute grows faster than bandwidth, the ridge point C/B increases: more reuse is needed to become compute-bound. If memory capacity grows without proportional bandwidth, larger models may fit but still execute slowly. If interconnect improves while compute is unchanged, larger sharding factors may become worthwhile.

Separate these hardware attributes:

| Attribute | Boundary it can move | What it does not establish alone |
|---|---|---|
| Sustained arithmetic throughput at actual precision | Compute/bandwidth crossover | End-to-end token throughput |
| Sustainable memory bandwidth | Streaming traffic limit | Random-access latency or capacity |
| Memory capacity available to workload | Residency/admission boundary | Speed within the resident regime |
| Cache size and associativity | Hot-set reuse boundary | Guaranteed cache residency |
| Link bandwidth and latency | Offload/sharding crossover | Effective overlap |
| CPU cores, memory, and instruction throughput | Dispatch, preprocessing, sampling limits | GPU kernel efficiency |
| Cooling and power envelope | Sustained time-dependent limits | Short-burst performance |
| Software/operator support | Supported fast-path boundary | Benefit for unsupported graphs |

Normalize working-set size by usable memory, traffic intensity by the measured ridge point, and exposed communication by compute time. These dimensionless coordinates aid comparison, but do not remove architectural differences such as cache policy or specialized instructions.

### 14.2 Laptop versus desktop

Form factor is not a resource model. Compare specific CPU/GPU/NPU configurations, memory arrangement, power policy, cooling, and runtime. A laptop may sustain a lower power level than its short-run boost; CPU and GPU can share a package or system power budget. Concurrent preprocessing can therefore reduce accelerator clocks as well as compete for memory.

Run short bursts and long steady-state tests. Report battery/AC state, power mode, ambient conditions where controlled, fan policy, and concurrent display/foreground activity if relevant. A rising latency curve needs clock, power, and temperature evidence before assigning it to thermal throttling. Compilation, cache growth, output length, and background work can also create temporal trends.

Cooling interventions or fixed power limits can help distinguish mechanisms, but changing power modifies both compute and memory behavior on some platforms. Treat the intervention as coupled. Recent thermal inference research combines simulation and experimental validation; simulated cluster-wide outcomes should not be relabeled as direct laptop measurements. [ETCInfer](https://arxiv.org/html/2609.15230v1).

### 14.3 Discrete memory, HBM, and unified memory

HBM is a memory technology; RAM is a broad category, not its opposite. Distinguish accelerator-local HBM or GDDR, host DDR, shared/unified LPDDR, and the interconnects between them. Also distinguish physically shared memory from a runtime's unified virtual address space that can migrate pages between physically separate memories.

A discrete accelerator can have excellent local bandwidth but an expensive host transfer boundary. A physically shared design may avoid explicit copies while retaining synchronization, cache-coherency, page-placement, and bandwidth-contention costs. Shared capacity is not wholly available to the model: the OS, CPU work, buffers, and runtime also consume it.

To test a shared-memory transition, vary CPU traffic while holding accelerator work fixed; then vary total working set and placement. To test migration, collect page-fault or migration evidence where available. A large nominal shared-memory size should never be substituted for measured accelerator-access bandwidth.

### 14.4 DGX Spark and RTX Spark need separate records

The product names are easy to conflate. The current DGX Spark page lists 128 GB unified LPDDR memory and 273 GB/s bandwidth. The RTX Spark specifications describe a different product family, including laptop and desktop power envelopes and configuration-dependent capacities. Record the exact product, configuration, OS, and software stack. [DGX Spark](https://www.nvidia.com/en-us/products/workstations/dgx-spark/), [RTX Spark specifications](https://www.nvidia.com/en-gb/products/rtx-spark/specifications/).

For such systems the key research question is often whether additional shared capacity allows a workload to remain resident that would offload on a smaller discrete GPU—and what bandwidth, compute, and software limits remain once it fits. A sparse low-precision advertised peak must not be inserted into a dense BF16 roofline calculation. Derive a separate ridge for each supported precision and operation, using measured effective throughput when possible.

### 14.5 NPUs and heterogeneous execution

An NPU can be efficient on supported, compiled shapes while graph partitioning, conversion, or unsupported operators cause CPU/GPU fallbacks. The transition may occur at an operator or shape boundary rather than a memory-size boundary. Trace execution placement and count transfers across every partition.

A recent smartphone study finds different preferred execution paths for prefill and decode within its tested Snapdragon implementations. That is a reason to test phases separately; it is not evidence that all laptop NPUs should follow the same placement rule. [Mobile LLM inference study](https://arxiv.org/html/2607.05475v2).

### 14.6 Servers, NUMA, and clouds

Multi-socket host placement matters even for GPU workloads. Remote feature buffers, offloaded weights, or preprocessing data can cross socket interconnects before crossing PCIe. GPU affinity and NIC affinity can determine whether communication takes a direct or indirect path. Capture topology rather than just counting devices.

The KTransformers study includes large dual-socket CPU/GPU systems with materially different local and cross-socket memory bandwidth. Its hybrid MoE results are evidence about a carefully configured host tier, not an automatic prediction for a consumer machine with ordinary RAM capacity. [KTransformers](https://madsys.cs.tsinghua.edu.cn/publication/ktransformers-unleashing-the-full-potential-of-cpu/gpu-hybrid-inference-for-moe-models/SOSP25-chen.pdf).

For cloud runs, record instance type, accelerator memory, effective topology, networking, storage, virtualization, and any visible contention. Repeat across allocations where practical. A multi-node crossover can move because of network oversubscription or a different collective algorithm. Separate provisioning/model-loading time from sustained service and include it when the workload is ephemeral.

Scale-out can produce apparent superlinear speedups if aggregate memory removes offload or changes the chosen algorithm. That is a valuable system result but not pure parallel arithmetic scaling. Label the before/after residency and implementation regimes.

## 15. A reproducible method for finding boundaries

### 15.1 Begin with a falsifiable transition hypothesis

Write: “With model, precision, runtime, and hardware fixed, increasing X is expected to change the limiting factor from A to B within interval [x_low,x_high], because predicted demand on B grows faster.” Add a competing explanation and an intervention that distinguishes them.

For example: “Increasing decode context should increase attention's share and eventually exceed weight-read demand; an alternative is a kernel switch. We will measure component time and traffic, inspect kernel identity, and repeat with reduced KV precision if supported.” Do not define success as simply finding a knee.

### 15.2 Establish a trustworthy measurement envelope

1. Save model revision, graph settings, library versions, compiler options, precision, quantization metadata, and device topology.
2. Verify outputs or task quality before comparing speed. For approximations, fix a quality target or report the Pareto frontier.
3. Separate load, compilation, warmup, steady state, and finalization. Retain raw timelines.
4. Control or record clocks, power state, temperatures, CPU affinity, background load, and cache policy.
5. Use synchronized device timing for kernels and wall-clock timing for complete operations; asynchronous host launch time is not GPU execution time.
6. Run telemetry-light timing trials separately from heavier profiler trials when profiling perturbs execution. Confirm the qualitative regime agrees.
7. Preserve failures and out-of-memory points. They bound the feasible region and must not disappear from the dataset.

Profiler metrics require interpretation: high utilization can include stalls, and counters can be architecture-specific or require replay. Use the tool's definitions and record collection mode. [Nsight Compute profiling guide](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html).

### 15.3 Sweep broadly, refine locally

Use a coarse logarithmic sweep to locate likely regions, followed by dense samples around each change. Add points around alignment boundaries and known scheduler limits. Do not assume one monotonic crossing: different kernels, cache levels, and capacity tiers can create several.

A practical initial map might cross batch with context for LLMs, samples with features for trees, or fanout with feature width for GNNs. Hold other variables fixed, then repeat slices for precision, hardware, and implementation. A full Cartesian grid can be prohibitively large; use screening to select influential axes, then refine their interactions.

Randomize or interleave test order when thermal drift and background load are plausible confounders. Also conduct deliberate ascending and descending sweeps to detect hysteresis from caching, allocator state, autotuning, or thermal history. Keep those purposes separate: randomization estimates average differences; ordered sweeps expose history dependence.

### 15.4 Measure sensitivity, not just utilization

A local finite-difference elasticity can summarize response:

`E_x = Δ log(T) / Δ log(x)`.

Here x may be context, batch, traffic volume, or a controlled resource rate. If T decreases approximately inversely with sustainable bandwidth, bandwidth sensitivity supports a bandwidth hypothesis. If changing a variable also changes kernel selection, power, or work, that elasticity is not a clean causal estimate.

Resource interventions can include resident versus offloaded data, controlled thread count, topology placement, precision changes, and algorithm substitutions. Frequency changes are useful only where available and interpretable; do not require privileged clock manipulation for every test. A predicted intervention should improve the constrained phase and should stop helping after another resource takes over.

Use negative controls: reduce a resource expected to be noncritical within a safe range, or optimize a phase predicted to be small. An unexpected response signals a missing dependency or mistaken attribution. Amdahl's law also provides a sanity check: eliminating a phase that occupies fraction f cannot exceed speedup `1/(1−f)` if all other work is unchanged.

### 15.5 Fit conditional models and report uncertainty

Fit simple piecewise or mechanistic models before using highly flexible predictors. Compare residuals across regions; a systematic residual jump often suggests an omitted kernel switch, capacity effect, or scheduler change. Do not force a smooth curve through a true discontinuity.

Report a transition interval bounded by observed samples, uncertainty on timing/component shares, and the evidence supporting attribution. Repeated runs should include independent process launches or allocations when those are meaningful sources of variance; repeated iterations inside one process are not automatically independent observations.

Use held-out shapes and, separately, held-out hardware to test portability. Predicting interpolation on one device is weaker evidence than predicting a boundary on a different memory/compute ratio. If prediction fails, revise the model or restrict its validity domain rather than averaging away the discrepancy.

For tail latency, retain enough independent requests to estimate the chosen percentile and report uncertainty. A p99 from a tiny sample is not credible. Bootstrap methods must respect clustering and temporal dependence where present; no universal repetition count is prescribed here.

### 15.6 Define a minimum evidentiary standard

A useful catalogue entry should contain:

- A fully specified workload and fixed variables, including dataset properties that influence locality or shape.
- A feasible region with failure points and operating-state constraints.
- A measured knee or boundary interval, with repeated observations.
- At least two plausible explanations considered.
- Component timing plus appropriate traffic, memory, scheduling, or placement evidence.
- A discriminating intervention and its outcome, or an explicit label that attribution remains correlational.
- Quality, throughput, latency, and energy boundaries of the measurement.
- A reproducible command/configuration and raw artifact references.

These are proposed research standards for this catalogue, not claims that every cited publication supplies all fields. The companion JSON template encodes them without inventing measured values.

### 15.7 Keep the unit of useful work stable

Transition experiments need at least two views: hardware work and task progress. The following metrics answer different questions and should not be substituted for each other.

| Metric | What it reveals | Main comparison trap |
|---|---|---|
| FLOPs and achieved FLOP/s | Arithmetic demand and execution rate | Counting dense-equivalent sparse work as executed work, or mixing precision ceilings |
| Bytes moved at each interface | Memory/link service demand | Using tensor size as if every byte crosses every interface exactly once |
| Generated tokens/s | Language-generation throughput | Different tokenizers, rejected speculative tokens, or excluding prefill |
| Input tokens/s | Prefill/training processing rate | Different sequence lengths, padding, masks, or prefix reuse |
| Time to first token / inter-token latency | Interactive behavior | Hiding queueing, cold starts, or tail stalls in an average |
| Requests/s meeting a declared SLO | Sustainable useful service | Dropping failed or timed-out requests from the denominator |
| Examples/s or samples/s | Pipeline throughput | Different sample sizes, augmentation, or numerical quality |
| Time and total work to target quality | Learning/application efficiency | Comparing different stopping rules or tuning budgets |
| Joules per useful output | Energy efficiency | Mixing accelerator-rail energy with whole-system wall energy |

Record padded versus useful tokens, actual versus nominal sparse work, and accepted versus attempted speculative work. A faster kernel can lower FLOP utilization if fusion removes redundant operations; lower measured FLOP/s can therefore accompany better end-to-end performance. Likewise, quantization changes byte demand and may change the operation mix, so a single “utilization” percentage is insufficient.

Energy can have a different optimum from latency. In the elementary model `E = integral P(t) dt`, more instantaneous power can reduce energy if runtime falls enough; conversely, extra concurrency can improve throughput while worsening latency. Record the measurement boundary and idle allocation policy. For cloud cost, use charged resource-time and useful completions, including idle replicas and startup when relevant, rather than an assumed proportionality between FLOPs and cost.

Finally, quantify boundary sensitivity. In the simple weight/KV model, doubling context halves the equal-traffic batch, while halving weight bytes also halves it. In the weight-dominated projection model, doubling bandwidth at fixed compute halves the estimated row crossover. These are local analytical predictions to test; a kernel switch, architecture change, or capacity constraint can invalidate their practical extrapolation.

## 16. What to investigate first within this priority

The highest-value first experiment is a **batch × context × precision map for a dense decoder on one machine**, with separate prefill and decode timing, live memory, weight/KV traffic estimates, kernel traces, and a CPU-dispatch check. It tests several common assumptions simultaneously and exposes whether predicted crossovers are reachable.

Next, repeat a small set of boundary-adjacent cases on a second memory architecture, then add one irregular workload and one training workload. This tests whether the framework generalizes beyond dense language models without requiring a huge model zoo immediately.

| Order | Boundary map | Reason for priority | Required outcome |
|---|---|---|---|
| 1 | Decode batch × context, two weight precisions | Distinguishes weight, KV, capacity, and dispatch effects | Boundary intervals plus unreachable-region mask |
| 2 | Resident versus offloaded execution | Capacity often changes feasibility and latency abruptly | Transfer timeline and complete request latency |
| 3 | Prefill shape × kernel/runtime | Separates compute growth from implementation discontinuities | Kernel-annotated shape map |
| 4 | Sustained execution versus short bursts | Essential for laptop/desktop comparisons | Time-aligned performance and operating state |
| 5 | Embedding or GNN locality/concurrency | Tests latency, cache, and pipeline explanations | Hot-set/fanout map with producer/consumer traces |
| 6 | Training microbatch × parallelism | Separates hardware efficiency from communication and learning | Step-time decomposition plus quality-controlled comparison |
| 7 | Open-loop serving load | Converts isolated speed into sustainable service | SLO-feasible region, queue growth, and client validation |

The research does **not** support a single universal ordering of models from least to most resource intensive, or a device ranking independent of workload. It supports conditional statements about demand, supply, residency, implementation, and operating state. A successful catalogue will preserve those conditions and make its boundary predictions falsifiable.

Open uncertainties remain: portable hardware counter interpretation; separating causality when precision changes kernels and quality together; realistic context/locality distributions; thermal behavior across systems; and transfer of results from rapidly changing 2026 runtimes. These are reasons to store the evidence and uncertainty alongside each boundary, rather than only recording a throughput score.
