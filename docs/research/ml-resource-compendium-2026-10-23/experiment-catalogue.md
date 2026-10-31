# Proposed benchmark and experiment catalogue

Companion to [the research compendium](compendium.md), 23 October 2026.

All cases below are proposals, not measured results. Bottleneck IDs refer to section 4 of the compendium. A suspected bottleneck must be confirmed by telemetry and an intervention. Software and datasets must be pinned before execution.

## How to select cases

Use three execution tiers: **local** (CPU or one supported accelerator), **capacity** (large RAM/VRAM or unified memory), and **distributed** (multiple accelerators or nodes). Tier labels describe intended scope, not hard memory requirements: exact model shapes determine feasibility.

For every case record end-to-end time, phase timings, peak host/device memory, quality, failures, exact software, hardware configuration, and operating conditions. Add energy only when measurable, with its boundary declared. Include cold-start and steady-state results where they answer different practical questions.

### A. Hardware, execution, and data-path probes

| ID | Case and tier | Controlled sweep | Suspected limits | Additional outputs / control |
|---|---|---|---|---|
| E01 | Dense GEMM, local | M/N/K, aligned/unaligned sizes, dtype | B01/B05 | FLOP/s and numerical error; isolate compile time |
| E02 | Memory streaming, local | Working set below/above cache, dtype | B02 | Effective GB/s; bytes actually read/written |
| E03 | Random gather, local | Index skew, stride, working set, query parallelism | B04 | Latency and achieved traffic; identical index trace |
| E04 | Host-device transfer, local | Payload size, pageable/pinned, sync/async | B06 | Directional bandwidth and overlap; verify copy completion |
| E05 | Dispatch and fusion, local | Operator chain length, eager/compile/replay | B05 | Kernel count, CPU gaps, startup amortization |
| E06 | Storage/input pipeline, local | Small files/shards, compressed/raw, cache state | B07/B08 | Read/decode throughput and accelerator wait |
| E07 | Thread and NUMA scaling, local/server | Threads, SMT, affinity, local/remote memory | B04/B08 | CPU time, memory traffic, wall time |
| E08 | Collective primitives, distributed | Message size, ranks, intra/inter-node topology | B09 | All-reduce/all-gather/all-to-all latency and payload rate |
| E09 | Precision support qualification, local | FP32/BF16/FP16/INT8/low-bit supported paths | B01/B12 | Actual operator/backend assignment and error |
| E10 | Sustained power/thermal behavior, local | Runtime duration, OEM mode, AC/battery | B11 | Throughput/temperature/clocks/power time series |
| E11 | Unified-memory contention, local | GPU-only versus concurrent CPU streaming | B02/B08/B11 | Shared-memory pressure, bandwidth, throughput |
| E12 | Cold load and compilation, all | Process/cache/engine cold versus warm | B05/B07 | Load/compile/first-result times and break-even reuse |

### B. Classical ML and data-intensive workloads

| ID | Case and tier | Controlled sweep | Suspected limits | Additional outputs / quality gate |
|---|---|---|---|---|
| E13 | Logistic/ridge, local | Rows/features/density/solver/threads | B01/B02/B14 | Loss, tolerance, accuracy; preprocessing separate |
| E14 | Random forest, local | Trees/depth/features/rows/workers | B04/B08/B03 | Accuracy, serialized model size, fit/predict time |
| E15 | Histogram boosting, local | Bins/features/leaves, CPU/GPU | B02/B03/B14 | Quality-matched runtime; bin-construction cost |
| E16 | Sparse tree storage, local | Fixed nnz with uniform/skewed row lengths | B03/B04 | Encoded representation size; identical task difficulty |
| E17 | External-memory boosting, capacity | In-core/host-backed/disk-backed cache | B03/B06/B07 | Time including data staging, quality |
| E18 | Kernel SVM, local | Samples/kernel/cache budget/tolerance | B03/B04/B14 | Accuracy, support vectors, convergence status |
| E19 | Gaussian process, local/capacity | Samples/conditioning/dtype/exact/approximate | B01/B03/B14 | Prediction error, uncertainty, numerical stability |
| E20 | K-means, local | Samples/dimensions/clusters/batch | B01/B02 | Inertia, iterations, fixed initialization policy |
| E21 | PCA/SVD, local | Matrix shape/rank/exact/randomized | B01/B03 | Reconstruction error and transform cost |
| E22 | ANN search, local/capacity | Index/recall target/query batch/residency | B03/B04 | Build time, bytes, recall, p99 query latency |
| E23 | Cross-validation/AutoML, local | Outer jobs × inner threads × trials | B08/B03/B14 | Full campaign time/energy and best held-out quality |
| E24 | Model explanation, local/capacity | Features/trees/rows/explanation type | B01/B03 | Attribution validity and output size; separate from prediction |

### C. Neural workloads and generation

| ID | Case and tier | Controlled sweep | Suspected limits | Additional outputs / quality gate |
|---|---|---|---|---|
| E25 | Dense CNN, local | Batch/resolution/precision/layout | B01/B02/B03 | Images/s, accuracy, peak activation memory |
| E26 | Depthwise versus dense CNN, local | Matched task/resolution/batch | B02/B05 | Quality-speed frontier; avoid parameter-only comparison |
| E27 | Image pipeline, local | Resident tensors versus decode/augmentation | B07/B08/B06 | Device idle intervals, full image-to-result latency |
| E28 | Detection, local | Image aspect/size/object count | B01/B05/B12 | mAP, post-processing time, dynamic-shape recompiles |
| E29 | 3D U-Net, capacity | Volume/patch/batch/overlap/checkpointing | B03/B01/B07 | Dice, seconds/volume, stitching cost |
| E30 | Encoder embedding, local | Sequence length/batch/bucketing | B01/B03/B05 | Embeddings/s, padding waste, retrieval quality |
| E31 | Dense LLM prefill, local/capacity | Prompt length/batch/attention kernel | B01/B02/B03 | TTFT, new input tokens/s, cache creation bytes |
| E32 | Dense LLM decode, local/capacity | Context/concurrency/weight precision | B02/B03/B05 | Per-user TPOT, aggregate output tokens/s, quality |
| E33 | Long-context capacity, capacity | KV dtype/length/live sequences | B03/B02 | Maximum successful context, retrieval/task quality |
| E34 | Quantization ablation, local | Weight bits/group size/calibration/backend | B02/B03/B12 | Calibration cost, quality, prefill/decode separately |
| E35 | Speculative decoding, local/server | Draft model/length/acceptance/load | B15/B01/B03 | Accepted versus drafted tokens, latency, verification correctness |
| E36 | Prefix caching, server | Shared-prefix fraction/cache size/routing | B02/B03/B13 | Hit/eviction counts, cold/warm TTFT, correct isolation |
| E37 | Chunked prefill, server | Chunk budget/input mix/offered load | B01/B13 | TTFT and inter-token tails, goodput |
| E38 | MoE inference, capacity/distributed | Expert routing skew/batch/placement | B03/B09/B10 | Per-expert loads, dispatch/combine time, task quality |
| E39 | Recurrent/SSM/hybrid, local | Sequence length/streaming state/backend | B01/B02/B12 | State bytes, latency, matched-task quality |
| E40 | Diffusion image generation, local | Resolution/steps/sampler/guidance/batch | B01/B03/B15 | Network evaluations, image quality/diversity, joules/image |
| E41 | Video generation, capacity | Frames/resolution/temporal attention/offload | B01/B03/B07 | Seconds/clip, temporal quality, encode/decode phases |
| E42 | Diffusion language generation, local/capacity | Block size/refinement steps/concurrency | B01/B15/B03 | First usable block, total latency, quality/diversity |
| E43 | Speech recognition, local | Duration/chunking/batch/backend | B01/B05/B08 | WER, real-time factor, first/final transcript latency |
| E44 | Multimodal inference, local/capacity | Crops/frames/audio length/prompt | B01/B03/B08 | Encoder/token-expansion/LLM phase times, task accuracy |
| E45 | Recommendation, capacity | Tables/cardinality/skew/hot set/multi-hot | B03/B04/B09 | AUC/log loss, cache misses, per-query tails |
| E46 | GNN, local/capacity | Degree/fan-out/features/sampling/layout | B04/B06/B07 | Sampled nodes/edges, gather time, official task metric |
| E47 | Scientific ML, local/capacity | Grid/precision/derivative order/horizon | B01/B03/B12 | Physical/relative error, stability, FFT/gradient time |
| E48 | Forecasting, local | History/horizon/variables/family | B01/B03/B14 | Forecast error on chronological splits, latency |

### D. Training, distribution, and complete applications

| ID | Case and tier | Controlled sweep | Suspected limits | Additional outputs / quality gate |
|---|---|---|---|---|
| E49 | Fine-tuning memory, local/capacity | Full/LoRA/QLoRA/rank/context | B03/B01/B14 | Time-to-quality, trainable/total params, peak states |
| E50 | Checkpointing tradeoff, local | Recompute granularity/microbatch | B03/B01 | Additional work versus feasible batch and time-to-quality |
| E51 | Optimizer comparison, local/server | SGD/AdamW/advanced methods, equal search | B14/B01/B03 | Step time, states, samples and wall time to target |
| E52 | Distributed training, distributed | DDP/state sharding/tensor/pipeline layouts | B09/B10/B03 | Scaling efficiency, exposed communication, quality |
| E53 | Distributed MoE, distributed | Expert/tensor layout/routing/placement | B09/B10 | All-to-all payload, rank imbalance, useful tokens/s |
| E54 | Prefill/decode disaggregation, distributed | Pools/KV transport/workload mixture | B09/B13 | SLO goodput per device and full request latency |
| E55 | Checkpoint save/restart, all | Size/storage/async save/restart location | B07/B09 | Pause, durable completion, recovery time, state correctness |
| E56 | Simulation RL, local/server | Environments/replay ratio/learner batch | B08/B14/B15 | Return versus time, simulator and learner utilization |
| E57 | LLM post-training, capacity/distributed | Rollout count/length/verifier/synchronization | B15/B10/B03 | Full cycle, accepted trajectories, task-quality gain |
| E58 | End-to-end RAG, local/server | Corpus/chunk/retrieval/rerank/context budget | B04/B07/B15 | Ingestion and query tracks, answer/retrieval quality |
| E59 | Agent tasks, local/server | Turns/tool delays/retries/reasoning budget | B15/B13 | Correct tasks/hour/joule, full token/tool accounting |
| E60 | Cloud elasticity and recovery, distributed | Replicas/startup/bursts/interruption | B07/B09/B13 | Provision-to-ready, backlog, useful work and billed hours |

## Detailed initial experiment recipes

### R1. CPU classical-ML scaling: E13–E16 and E23

**Question:** Does more parallelism improve actual completion time, or merely increase contention and memory use?

Use a fixed synthetic classification generator plus one frozen public task. Begin with row counts of 10,000, 100,000, and 1,000,000 and feature counts 32 and 256; these are proposed points, not guaranteed feasible allocations. Preflight sizes and cap them against available RAM. Keep informative-feature ratio, noise, and split fixed.

Compare one thread, physical-core count, and logical-core count; then compare sequential cross-validation with parallel folds. Measure parsing/encoding, fit, prediction, total wall time, CPU time, RSS, and quality. Include CPU and GPU boosting only where supported, and include transfer/binning in the end-to-end track.

**Evidence criterion:** A plateau with rising thread count plus memory/scheduler evidence supports a resource bottleneck. A changed tree quality or different solver tolerance invalidates a pure speed comparison. Run E16 separately with equal nonzeros and different row-length skew to isolate representation overhead.

### R2. CNN compute versus input pipeline: E25–E27

**Question:** Is the accelerator waiting for input, or is convolution itself the limit?

Choose one dense CNN and one depthwise CNN with frozen checkpoints or training recipes. Start at 224-pixel input resolution and batches 1, 8, 32, increasing only when feasible. Compare pre-created device tensors, host-resident decoded tensors, and encoded image files with the same effective preprocessing.

Sweep loader workers over 0, 2, 4, and a machine-appropriate larger value; sweep pinned-memory transfer where supported. Compare layout and precision separately. Record GPU phase time, full batch time, decode/augmentation time, CPU utilization, transfer timeline, images/s, and accuracy.

**Evidence criterion:** If resident inputs remove idle gaps and improve end-to-end throughput while kernels are unchanged, the real input path is limiting. Do not present resident-tensor throughput as image-file throughput.

### R3. LLM resource-regime map: E31–E34

**Question:** Where do compute, bandwidth, and capacity dominate on each machine?

Use a small dense model and a larger dense model with fixed revisions and tokenizer. Proposed initial prompt lengths are 128, 2,048, 8,192, and 32,768 tokens, subject to supported context. Output lengths are 128 and 512; concurrency starts at 1, 2, 4, and 8. Measure prefill and decode independently and then through the actual serving interface.

Begin with a supported reference precision, then test one documented 8-bit or 4-bit implementation. Record actual weight bytes, KV allocation, peak memory, precision metadata, TTFT, TPOT, per-user rate, aggregate rate, and task quality. For controlled fixed-length tests, declare EOS handling; realistic quality tests retain ordinary stopping behavior.

**Evidence criterion:** Construct a regime map, not one score. Weight-bandwidth limitations should respond to weight-traffic changes; KV limitations should increase with cached context; capacity failures should appear as a boundary with explicit errors. Different attention architectures require separate maps.

### R4. Fit versus useful speed: E17, E33, E49

**Question:** What does extra RAM/unified memory actually enable, and at what latency cost?

Choose a workload that fits fully, one close to the available device-memory limit, and one requiring supported offload. Record observed allocation, not only theoretical weight size. Compare full residency, partial offload, and lower-precision full residency at validated quality.

Measure initial load, steady-state transfer, swap/page faults, task time, joules/task, and maximum complete context or batch. On unified-memory systems add CPU memory traffic as a controlled interference case. On discrete systems record the negotiated PCIe path.

**Evidence criterion:** Feasible-but-slow is a separate outcome from infeasible and from fast. Any quality-changing precision choice is reported on the quality-efficiency track.

### R5. Sustained laptop and small-desktop behavior: E10–E11

**Question:** Does short-run performance represent sustained operation?

Use one compute-heavy workload and one bandwidth-heavy workload. Log environmental and OEM settings. Measure startup and a proposed 30-minute sustained workload, extending if temperatures or clocks have not stabilized. Repeat in the same declared power mode. Battery tests form a separate track with charge state and power source recorded.

Compare first-minute and steady-state windows, but retain the entire timeline. Add a realistic CPU preprocessing task to test shared power/cooling and memory pressure. Use a whole-system meter where possible and keep charging behavior controlled.

**Evidence criterion:** Attribute slowdown to thermals only with corroborating temperature/clock/power telemetry; compilation, cache changes, memory pressure, and background activity are alternative causes.

### R6. Serving under realistic load: E35–E37 and E54

**Question:** Which scheduler improves useful throughput under the latency requirement?

Fix a trace with short-chat, long-document, and long-output requests. Declare length distributions and prefix sharing. Test closed-loop concurrency, then open-loop rates below, near, and above saturation. Compare baseline, chunked prefill, prefix caching, and speculative decoding individually before combinations.

Predeclare TTFT and inter-token SLO thresholds appropriate to the application; record joint per-request compliance, not separate averages only. Count rejections and timeouts. For split prefill/decode, include KV transport and all provisioned devices in cost/efficiency.

**Evidence criterion:** A throughput increase with worse SLO goodput is not a win for the stated objective. Speculation must count draft cost and accepted-token rate. Cache tests need both warm and cold populations.

### R7. Diffusion quality versus resources: E40–E42

**Question:** Does an optimization preserve the useful output distribution?

For images, freeze prompts, seeds, output resolution, and evaluator. Compare supported samplers and step counts such as 10, 20, and 40, with guidance accounted for in actual network evaluations. Measure text encoder, denoising, VAE, and encoding phases.

Use automatic quality measures plus a declared human/task check where automatic metrics are inadequate. For video include temporal consistency. For diffusion text record refinement passes, block size, first usable block, full latency, and diversity; compare with a tuned autoregressive baseline at matched quality.

**Evidence criterion:** Fewer denoising steps are not a hardware speedup by themselves. Report the entire quality/latency/energy frontier and distillation cost if amortization is part of the claim.

### R8. Irregular-data workloads: E22, E45, E46

**Question:** Do realistic skew and graph structure change the bottleneck?

For ANN, fix vectors and exact-neighbor ground truth, then sweep index/search effort at a fixed recall target. For recommendation, vary popularity skew and hot-set size without changing total table bytes. For GNNs, record actual sampled nodes/edges and vary fan-out and layout while preserving the task split.

Measure random access, cache behavior where exposed, memory capacity, gather/sampling phases, latency distributions, and task quality. Separate index/table initialization from query throughput.

**Evidence criterion:** A warm hot-set result must not stand in for cold/uniform traffic. Sampling fewer neighbors may lower cost by changing the learning problem; the quality gate must catch that.

### R9. Training memory and optimizer efficiency: E49–E51

**Question:** Which method reaches the target within the machine's memory and time budgets?

Use a fixed task and comparable tuning budget. Compare full fine-tuning, LoRA, and QLoRA as separate algorithms. Within each, sweep microbatch, gradient accumulation, and activation checkpointing. Keep effective batch and data order controlled where meaningful, and document layers whose behavior differs with microbatch size.

Record total/trainable parameters, optimizer-state bytes, activations, recomputation, throughput, validation time, and steps/samples/wall time to target. Include all tuning trials in a campaign-cost view.

**Evidence criterion:** A method that fits but fails the quality target is not a successful substitute. A faster optimizer step does not prove faster learning. A more expensive step can still win time-to-quality.

### R10. Multi-device scaling: E08 and E52–E54

**Question:** Is added hardware doing useful work or exposing communication overhead?

Characterize links first. Then test 1, 2, 4, and more devices as available, using fixed work for strong scaling and fixed per-device work for weak scaling. If the one-device case cannot fit, declare the smallest feasible baseline.

Compare replicas against sharding for inference and compatible training parallelism strategies. Measure exposed communication, synchronization, per-rank work, network bytes, pipeline bubbles, and quality. For MoE include routing skew and topology-aware placement.

**Evidence criterion:** Superlinear changes can arise from moving into a better cache/capacity regime; investigate rather than discarding or advertising them without explanation. Scaling claims must include device count and topology.

### R11. RAG and agents: E58–E59

**Question:** What resources are required per correct completed task?

Freeze corpus, prompts, task checker, and tool environment. Separate ingestion from query serving. Record embedding, retrieval, reranking, prompt assembly, prefill, decode, tools, retries, and total latency. Compare retrieval depth and context budget under answer-quality constraints.

For agents, use a deterministic replay track to isolate systems behavior and a live decision-making track for task success. Keep tool delays explicit; replay performance is not proof of live agent capability.

**Evidence criterion:** Faster model tokens can have little effect if tools or repeated failures dominate. Count failed attempts in the cost of successful tasks.

### R12. Capability and backend portability: E09 and E12

**Question:** Can the intended hardware path actually execute this model correctly?

Export or load the same small representative graph on each supported runtime. Inspect operator assignment, conversions, fallback, compile duration, and numerical output. Repeat with dynamic shapes and representative unsupported/custom operations.

Keep native, partial-fallback, emulated, and unsupported results distinct. Freeze Windows/Linux/macOS and CPU ISA as metadata. For NPUs, test prefill-like and decode-like shapes separately.

**Evidence criterion:** An advertised dtype or TOPS value is not sufficient qualification. A successful output with substantial CPU fallback measures a heterogeneous pipeline and must be labeled accordingly.

## Reporting and acceptance

Each published result should include the exact hypothesis, baseline, changed factor, workload, quality requirement, device/stack, repetitions, uncertainty, resource trace, failures, and interpretation. Use the [run-record template](run-record-template.json) as a starting contract.

Recommended result statuses: `success`, `quality_failed`, `oom_device`, `oom_host`, `unsupported`, `compile_failed`, `numerical_failure`, `timeout`, `interrupted`, and `invalid_measurement`. Store missing metrics as null with a reason; never as fabricated zero values.

The first release should implement a small, reliable subset spanning compute, bandwidth, capacity, input, and sustained behavior. The full 60-case catalogue supplies expansion targets without requiring every device to run every case.
