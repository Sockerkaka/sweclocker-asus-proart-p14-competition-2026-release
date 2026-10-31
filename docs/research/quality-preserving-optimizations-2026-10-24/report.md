# Quality-preserving optimizations: useful performance and regression boundaries

Research cutoff: 24 October 2026. Companion material: [evidence tables](evidence-tables.md), [benchmark protocols](experiments.md), and [source ledger](evidence-ledger.md).

## 1. What the research supports

There is no generally best quality-preserving optimization. There are transformations with different guarantees, and workloads on which their benefits outweigh their costs. The practical research question is therefore:

> For a specified model, task distribution, quality tolerance, hardware configuration, load, and deployment horizon, which transformations improve the cost of completing acceptable work?

Three findings organize this study. First, avoiding redundant movement and computation can improve performance without intentionally changing the mathematical model. Second, numerical compression and algorithmic approximation need task-specific validation even when their original papers report negligible loss. Third, overhead and workload changes can reverse a speedup independently of quality. These are separate axes; neither theoretical equivalence nor a good average benchmark score settles the entire question.

Several especially useful pieces of evidence illustrate this:

- PyTorch's BERT sparsity tutorial contains a small-batch slowdown alongside larger-batch gains and a nonzero F1 difference. A smaller model representation is insufficient evidence of faster execution. [Sparse BERT tutorial](https://docs.pytorch.org/tutorials/advanced/semi_structured_sparse.html).
- KIVI's reported throughput gain uses additional batching enabled by lower KV memory. It must not be read as an equal-batch latency result. [KIVI, section 4.2.4](https://arxiv.org/html/2402.02750v2).
- Exact speculative sampling can preserve the target distribution, while the newer SPEED-Bench shows that draft overhead, workload composition, and concurrency determine whether it is faster. [Original algorithm](https://arxiv.org/abs/2211.17192), [SPEED-Bench](https://arxiv.org/html/2604.09557v2).
- The Apertus report documents a throughput improvement from FP8 that was abandoned after delayed training instability. Short performance runs cannot establish long-run training quality. [Apertus, appendix D](https://arxiv.org/html/2509.14233v2).

These observations motivate an optimization catalogue that records the **conditions of validity**, not a universal speedup beside each method name.

## 2. Define preservation before measuring speed

Use the following guarantee classes. They describe the claim being tested, not a permanent certification of a library or method.

| Code | Preservation claim | Suitable evidence | What it does not establish |
|---|---|---|---|
| B | Bitwise identity for a declared boundary | Exact comparison or hashes of all relevant outputs/state | Identity across another platform, revision, seed, or execution mode |
| N | Same mathematical operation, with numerical differences allowed | Derivation, implementation checks, output/gradient tolerances, task evaluation | Identical tokens or training trajectory |
| D | Same probability distribution as a specified reference sampler | Correct algorithm and assumptions; implementation-level sampling checks | Same-seed output identity or equivalence to a different target model |
| E | Empirical noninferiority on declared tasks | Predeclared margin, uncertainty analysis, subgroup evaluation | Preservation outside the evaluated distribution |
| T | Faster training to a declared quality target | Repeated full training comparisons, tuning budget, attainment/failure accounting | Equivalent parameters, gradients, or learning dynamics |

A candidate can carry several claims at different boundaries. Lossless storage conversion may be B for decoded arrays, N for the model run after a different batching schedule, and E for final task scores. A faster optimizer is principally T. Quantization is E, even if one intermediate rescaling transformation is algebraically exact.

Bitwise tests are useful for detecting preprocessing mistakes, cache corruption, and serialization bugs. They are an unnecessarily strict universal requirement for floating-point accelerator comparisons: mathematically identical batched and unbatched operations can use different reduction orders. Conversely, merely checking that outputs are finite is far too weak. [PyTorch numerical accuracy](https://docs.pytorch.org/docs/2.14/notes/numerical_accuracy.html).

Numerical tolerances require a declared scale. Specify absolute and relative error, the reference dtype, which tensors are inspected, and why those tolerances matter. Compare a distribution of errors, including outliers, rather than a single average. For training, include gradients and optimizer updates on diagnostic steps. For autoregressive generation, tiny logit differences near a decision boundary can change subsequent tokens; task-level validation remains necessary when bitwise identity is not the contract.

Distributional preservation deserves special treatment. Correct rejection-based speculative decoding verifies proposals against the target and handles rejection with the prescribed correction. Low draft acceptance hurts performance; it does not, by itself, invalidate that distributional guarantee. Heuristic acceptance, modified vocabulary support, or an altered target can change what is preserved. Distributional tests on finite samples may expose bugs, but cannot replace the algorithm's argument or prove equality for every prompt.

Empirical preservation needs a domain. “Quality-preserving INT4” is incomplete. A usable statement names the checkpoint, quantizer and settings, calibration distribution, evaluation tasks, context lengths, languages, decoding policy, and accepted loss. Similar aggregate scores can coexist with different failures, abstentions, calibration, or subgroup outcomes.

## 3. Useful performance is a constrained comparison

For inference, first decide whether a configuration satisfies all required quality and reliability gates. Among those that qualify, compare latency, throughput, energy, memory, and cost. Keep a Pareto frontier when no single configuration dominates all objectives.

For tasks with meaningful per-request success labels, define:

`useful throughput = completed requests satisfying task and latency criteria / measured wall time`.

Count timeouts, invalid outputs, rejected requests, retries, and failures in the workload accounting. Do not quietly drop them from the denominator or report only completed easy requests. Some quality metrics exist only at dataset level; in that case apply a dataset-level gate and report SLO goodput separately instead of inventing per-request correctness.

For training, use elapsed time to an independently checked validation target, plus the probability of reaching it within budget. Include relevant setup, compilation, evaluation, checkpoint, and recovery costs. A failed run is a failure or a right-censored observation at its budget, not a very fast training run. Report fixed-step and fixed-token performance as diagnostics, alongside time-to-quality.

The MLCommons AlgoPerf framework uses time-to-target with fixed systems and distinguishes tuning regimes. Its October 2026 report explicitly separates sample efficiency from runtime efficiency; expensive optimizer steps can negate improvements in steps required. These findings are confined to the benchmark's workloads and rules. [AlgoPerf framework](https://mlcommons.org/benchmarks/algorithms/), [2026 results report](https://arxiv.org/abs/2610.13036).

Likewise, MLPerf Inference separates accuracy qualification from performance runs, with task-specific targets. That is a useful structural precedent, not a reason to impose the same percentage tolerance on unrelated tasks. A relative fraction of a reference score and an absolute percentage-point margin are different requirements. [MLPerf submission guidelines](https://github.com/mlcommons/inference/blob/master/Submission_Guidelines.md).

Keep at least four performance views:

1. **Matched execution:** same model, batch, shape, requests, and numerical contract where possible. This isolates implementation effects.
2. **Matched resource budget:** permit larger batches or contexts within the same memory, device, or energy budget. This captures capacity benefits.
3. **Matched service target:** optimize configuration subject to the same quality and latency requirements. This is often the deployment-relevant comparison.
4. **Full lifecycle:** include conversion, calibration, retraining, indexing, compilation, and amortization over expected use.

Do not merge these into one “speedup.” An optimization can win in the second view and lose in the first. If the baseline does not fit, report a feasibility change; a speedup ratio against an unexecutable baseline is undefined.

## 4. Optimizations with strong semantic foundations

### Fused kernels and exact attention

FlashAttention reduces attention's memory traffic through tiling while retaining the dense attention operation; the paper also discusses a distinct approximate block-sparse extension. Those must have separate catalogue entries or settings. A fused dense implementation does not acquire the approximation's quality risk merely because both are called efficient attention. [FlashAttention](https://arxiv.org/abs/2205.14135).

The proposed test is to compare supported masks, head dimensions, dtypes, sequence lengths, forward outputs, and backward gradients against a trusted implementation. Then measure complete model execution. When another operation dominates, a large attention-kernel gain can produce little end-to-end improvement. Unsupported configurations can cause fallback, additional layout conversions, or errors. Treat these as measured implementation behavior, not proof that the attention algorithm itself regressed.

### Compilation and graph replay

Compilation can reduce dispatch and fuse operations, but preparation and recompilation belong in the accounting. PyTorch documents guard failures, shape-driven recompilation, and eventual fallback when limits are reached. Static benchmark shapes may therefore substantially overstate gains on a shape-diverse stream. [Compiler API](https://docs.pytorch.org/docs/stable/generated/torch.compile), [compile-time guidance](https://docs.pytorch.org/docs/main/user_guide/torch_compiler/compile/programming_model.reducing_compile_time.html).

Separate a warm compiled kernel benchmark from an application launch benchmark. Record cache state, shape distribution, graph-break count, compiled regions, replay eligibility, and reserved memory. Correctness checks must cover actual dynamic branches and shapes; passing a single capture example does not validate all future inputs. A deliberately specialized artifact can be useful, but its supported input envelope must be explicit.

### Packing and batching

Eliminating padding is attractive because padding is not useful work. However, the transformation must preserve intended sequence boundaries, positional behavior, attention masks, label masks, and loss normalization. In training, equal tokens per step does not necessarily mean equal examples, equal loss weighting, or equal optimizer updates. Packing research is relevant precisely because implementation and training-policy choices are intertwined. [Packing with Flash Attention](https://arxiv.org/abs/2407.09105).

Use two tests: an equivalence test with fixed logical examples and weighting, and a fully retuned throughput-to-quality test. Reordering by length can alter training order; packing short independent examples as one continuous document changes the task unless cross-example attention is blocked as intended. The latter is a modeling choice, not an exact performance transformation.

### Memory management and exact reuse

PagedAttention addresses KV allocation waste and sharing. It does not inherently discard context. Prefix caching reuses already computed states for a matching prefix and primarily saves prefill work. The benefit depends on actual reuse, not merely a short repeated phrase somewhere in a prompt. [PagedAttention](https://arxiv.org/abs/2309.06180), [vLLM prefix caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching.html).

A benchmark should verify cache identity across model revisions, adapters, positional settings, tokenization, and multimodal inputs as applicable. Semantically similar prompts are not interchangeable states. Approximate semantic response caching belongs in E, not in exact prefix caching. Use cold, warm, mixed-hit, and invalidation trials. Also measure whether cache occupancy changes the capacity available for active requests.

### Checkpointing, sharding, and offload

Activation checkpointing exchanges recomputation for saved activations. Correct recomputation requires attention to randomness and mutable state; PyTorch explicitly warns that differing forward and recomputation behavior can yield incorrect gradients. Its default determinism check is not a full tensor-value equality proof. [Checkpoint documentation](https://docs.pytorch.org/docs/2.14/checkpoint.html).

Sharding and offload instead redistribute state across devices or memory tiers. ZeRO-Infinity demonstrates heterogeneous GPU, CPU, and NVMe use, but its cluster results should not be transplanted to a laptop link. [ZeRO-Infinity](https://arxiv.org/abs/2104.07857).

For both, run a matched global-batch control before exploiting the extra memory. If memory savings allow larger microbatches while keeping the global update and loss weighting fixed, utilization may improve. If they change the global batch or optimizer schedule, convergence must be reevaluated. For offload, distinguish host memory capacity from transfer bandwidth, NUMA placement, page migration, and storage performance. Capacity and speed are different benefits.

### Input pipelines

Prefetch, caching, asynchronous transfers, and efficient storage can remove accelerator starvation. FFCV combines several such techniques; its full-system results cannot identify the benefit of one component in isolation. [FFCV](https://arxiv.org/abs/2306.12517).

Preserve decoded values for the lossless test. Cache deterministic preprocessing separately from stochastic augmentation. Freezing an augmented view, changing resize interpolation, dropping slow records, or weakening shuffle can change training. Record conversion time, cache construction, host memory, worker CPU time, and cold-storage behavior. A loader optimization can regress on a small-memory laptop because its buffers compete with the model and operating system, even if it benefits an otherwise idle server CPU.

## 5. Reduced precision: a family of conditional claims

### Mixed precision and FP8 training

The classic mixed-precision training work uses higher-precision master weights and loss scaling to manage limited FP16 range, with results across several neural-network families. It supports a carefully designed recipe rather than arbitrary conversion of every operation and state tensor. [Mixed Precision Training](https://arxiv.org/abs/1710.03740).

FP16, BF16, FP8 variants, and integer formats differ in range, precision, scaling, accumulation, and hardware execution. Store the complete recipe: operation dtype, accumulator dtype, master weights, optimizer-state dtype, scale granularity, update interval, clipping, and fallback. Dtype names alone are not comparable algorithms.

Long-run evidence is especially informative. Scaling FP8 training to trillion-token LLMs reports a modified recipe addressing delayed outlier amplification, with a 7B model on 256 Gaudi2 accelerators and up to about 34% throughput improvement. This is evidence for that recipe and setting. [FP8 scaling study](https://arxiv.org/abs/2409.12517).

The Apertus 8B experiment switched late in pretraining to a Current Scaling FP8 recipe. Throughput rose from 6.96k to 8.79k tokens/s/GPU, but loss instability after roughly 300B tokens led to rollback. The contrast shows why a successful short FP8 pilot cannot certify the intended training duration. It does not establish that all FP8 recipes fail. [Apertus appendix D](https://arxiv.org/html/2509.14233v2).

Proposed monitors include loss, gradient norms, nonfinite counts, scale saturation, skipped updates, validation quality, and recovery work. Compare continued training from the same checkpoints and data order where feasible, including late-stage checkpoints. Short diagnostics can reject clearly unsafe configurations; they cannot alone establish long-run convergence.

### Weight and activation quantization

GPTQ and AWQ are examples of post-training weight quantization, with different calibration methods. SmoothQuant addresses weight-and-activation quantization by redistributing scale before quantization. Their performance depends on the kernels and execution shape that consume the representation. [GPTQ](https://arxiv.org/abs/2210.17323), [AWQ](https://arxiv.org/abs/2306.00978), [SmoothQuant](https://arxiv.org/html/2211.10438v7).

SmoothQuant's A100 experiments distinguish context-stage and decoding measurements. They also show a contrasting mixed-precision quantization implementation that frequently reduces memory without improving latency. The engineering implication is to measure conversion and special-case handling, not infer speed from bitwidth.

Calibration is part of the trained artifact. Record examples, token budget, domains, length distribution, seed, excluded layers, group sizes, and scale settings. Use held-out evaluation after settings are chosen. Calibration cost should be reported even when the benchmark consumes a prebuilt quantized checkpoint; it is paid somewhere in the lifecycle.

Broader evaluations temper the original positive results. The IJCAI 2025 study spanning 1B–405B instruction models and 13 datasets reports task-dependent failures, including instruction following and hallucination detection. The long-context study tests five models and five quantization methods across 9.7K examples; its results vary with context, language, and task. Neither supports a universal bitwidth threshold. [Cross-task evaluation](https://arxiv.org/abs/2409.11055), [long-context evaluation](https://arxiv.org/html/2505.20276v3).

Use perplexity as a diagnostic, not as the sole gate for chat, code, structured output, or factual tasks. Separate weight-only changes from activation changes and KV changes. A large quantized model beating a smaller high-precision model is a resource-budget comparison, not evidence that quantization preserved the larger model's quality.

### KV quantization and eviction

KIVI quantizes keys and values differently. Its efficiency experiment increases batch size until memory exhaustion. The detailed conditions are in the evidence table; it does not establish a single-user long-context speedup. [KIVI efficiency experiment](https://arxiv.org/html/2402.02750v2).

Eviction has a different mechanism: it removes access to selected states. The Pitfalls of KV Cache Compression studies five eviction methods on Llama3.1-8B and Qwen2.5-14B using multi-instruction prompting, finding uneven instruction degradation. Hold Onto That Thought reports that low cache budgets can lengthen reasoning traces. [Instruction-following study](https://arxiv.org/abs/2510.00231), [reasoning study](https://arxiv.org/abs/2512.12008).

Consequently, measure final answers, instruction compliance, retained-context sensitivity, actual output lengths, and end-to-end latency. A smaller cache per token can be offset by more generated tokens. Treat the statement “same quality at a smaller cache” as a setting-specific E claim, never as N or D merely because benchmark averages are close.

## 6. Speculation, sparsity, and model adaptation

### Speculation

In exact speculation, draft quality affects accepted work and overhead. The original paper reports 2–3× acceleration for its T5-XXL setup while retaining the target distribution. This is not a multiplier for every autoregressive model or serving load. [Speculative decoding](https://arxiv.org/abs/2211.17192).

SPEED-Bench's 2026 experiments use B200 hardware, including multi-device cases, real semantic categories, and varying concurrency. Its batch-32 evaluation observes N-gram speculation slowdowns; external drafters can also cost more despite similar accepted lengths. Synthetic easy inputs can misrepresent the workload. [SPEED-Bench](https://arxiv.org/html/2604.09557v2).

Report committed target tokens per verification cycle, draft tokens attempted, rejection frequency, verification time, draft time, extra memory, and full request latency. Do not count rejected proposals as delivered throughput. Distinguish an optimized implementation of the same target from a quantized target plus speculation: the latter's distributional guarantee is only relative to its actual target.

### Sparsity and pruning

SparseGPT provides evidence that large models can tolerate substantial pruning in evaluated settings. It does not establish that arbitrary zeros accelerate dense kernels. [SparseGPT](https://arxiv.org/abs/2301.00774).

The PyTorch tutorial demonstrates both shape-dependent runtime and a quality tradeoff. The evidence table records its measurements. Whether the remaining F1 loss is acceptable depends on the predeclared gate. [Sparse BERT experiment](https://docs.pytorch.org/tutorials/advanced/semi_structured_sparse.html).

The proposed catalogue must distinguish existing exact structural sparsity from pruning nonzero weights. The former may preserve the operation; the latter changes the model. Record pattern, compression format, metadata, sparse-kernel dispatch, layer coverage, recovery training, and supported hardware. Report end-to-end effects after conversion overhead, especially for small batches.

### LoRA, QLoRA, and distillation

QLoRA demonstrates memory-efficient adaptation through frozen quantized weights and trainable low-rank adapters, including a 65B model on a 48GB GPU. LoRA Learns Less and Forgets Less finds that adaptation quality and retention differ from full fine-tuning across programming and mathematics regimes. These are compatible findings: matching selected instruction tasks does not imply matching every adaptation problem. [QLoRA](https://arxiv.org/abs/2305.14314), [LoRA comparison](https://arxiv.org/abs/2405.09673).

Evaluate new-task quality and retained base capabilities separately. Include adapter rank and placement, optimization settings, quantized base, merged versus unmerged deployment, and the memory needed for activations. Report time-to-target, not just trainable parameter count. If full tuning does not fit locally, compare against an explicit feasible alternative or report a capacity benefit.

Distillation and fewer-step diffusion are model or sampler changes. Latent Consistency Models demonstrate few-step image generation through distillation, with a reported 32 A100 GPU-hour training cost for the described 768×768 model. This supports a useful alternative system, not identical image distributions to the teacher. [Latent Consistency Models](https://arxiv.org/abs/2310.04378).

For image generation, compare prompt adherence, diversity, artifacts, text rendering, and task-relevant image metrics. Include text encoder and decoder time: halving denoising work need not halve end-to-end latency. Distillation preparation is amortized over deployment volume, and a different guidance or sampler recipe requires fresh quality testing.

## 7. Extend beyond language models

Approximate search, graph sampling, numerical solvers, and histogram trees are essential to a catalogue intended to explain general ML systems.

| Family | Optimized component | Quality checks beyond throughput | Critical control |
|---|---|---|---|
| Retrieval/recommendation | ANN index, vector quantization, candidate count | Recall@k, ranking quality, downstream answer success, rare-item coverage | Same vectors, queries, filters, distance definition, exact reference subset |
| Graph learning | Neighbor sampling, partition sampling, cached embeddings | Task accuracy, subgroup/degree performance, convergence, inductive test performance | Same graph split, feature availability, preprocessing and sampling policy |
| Gaussian processes and linear algebra | Preconditioning, iterative solves, stochastic estimates | Residuals, posterior means/variances, calibration, predictive likelihood | Same kernel/objective; tolerance and conditioning reported |
| Gradient-boosted trees | Histogram bins, approximate splits | Task metric, calibration, minority-class or tail error | Same data and feature semantics; fair hyperparameter budgets |
| Vision and audio | Reduced resolution, token/frame dropping, early exit | Small-object/OCR quality, segmentation boundaries, word error rate, subgroup errors | Same evaluation inputs and downstream task; count removed work explicitly |

Faiss offers both exhaustive and approximate indexes. Accelerating exhaustive distance search is conceptually distinct from reducing recall through restricted search or compressed vectors. Include index build/training time, memory, query batches, and updates. A retrieval-quality gate does not automatically establish RAG answer quality. [Faiss index documentation](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes), [GPU similarity search](https://arxiv.org/abs/1702.08734).

Cluster-GCN exploits graph structure by training on sampled clusters. Its computation is not identical to an arbitrary full-graph update. Evaluate the learning procedure through quality and convergence, and separate partition preprocessing from iteration cost. [Cluster-GCN](https://arxiv.org/abs/1905.07953).

GPyTorch's BBMM formulation uses batched iterative methods and preconditioning. “Exact GP” identifies the underlying model; finite solve tolerances and stochastic numerical estimates still matter. A small algebraic residual can be insufficient when conditioning amplifies error. [BBMM](https://arxiv.org/abs/1809.11165).

XGBoost's `exact`, `approx`, and `hist` methods do not search identical split candidates. Faster histogram training is therefore a quality-constrained algorithm comparison, not numerical equivalence to the exact method. Also, exact split search is not a guarantee of better held-out generalization. [XGBoost tree methods](https://xgboost.readthedocs.io/en/stable/treemethod.html).

The vision/audio row is a proposed extension with thinner direct evidence in this package. It deliberately receives no published speedup claim. Its tests should be admitted only after task-specific sources and baselines are added; it is included to prevent the catalogue from silently treating input reduction as a lossless optimization.

## 8. Hardware and deployment conditions

The following are deductions from the mechanisms and proposed comparisons, not measured device rankings. Record the actual SKU and topology rather than assuming that “laptop,” “server,” “cloud,” or “Spark” describes the relevant hardware capabilities.

| Deployment | Likely benefit to investigate | Conditions that can reverse it | Required measurement |
|---|---|---|---|
| CPU-only laptop or desktop | Quantized weights, vectorized kernels, locality, efficient loaders | Unsupported instructions, conversion overhead, cache overflow, excessive threads | Real kernel/backend, sustained frequency, thread affinity, DRAM traffic |
| Laptop discrete GPU | Quantization/checkpointing avoids capacity failure; fused kernels reduce work | Shared power budget, thermal throttling, constrained VRAM, CPU–GPU transfers | Sustained wall time and energy, VRAM/RAM peaks, power mode, thermals |
| Desktop discrete GPU | Long-lived compile caches, low-batch quantization, local fine-tuning | Unsupported low-bit format or sparse shape; PCIe offload costs | Native kernel availability and matched batch/quality comparisons |
| Unified-memory workstation or compact AI system | Larger accessible working set, fewer explicit copies in some paths | Shared bandwidth, page placement/migration, CPU/GPU contention | Resident working set, locality, bandwidth, page faults, actual memory topology |
| HBM-equipped accelerator server | Batching, fusion, FP8, structured sparsity, larger caches | Compute saturation, padding, dequantization, communication, draft contention | Per-phase utilization, bandwidth, quality gate, latency distribution |
| Multi-GPU server | Sharding/offload enables scale; parallel execution | Collective overhead, synchronization, imbalance, small per-device batches | Interconnect, communication bytes/time, global batch, numerical settings |
| Multi-node or elastic cloud | Phase separation, elastic replicas, large-scale adaptation | KV transfer, cold starts, recompilation, idle provisioned devices, churn | Goodput per allocated cost, cold/warm behavior, all-device energy |

HBM, GDDR, and system RAM are not interchangeable units of capacity. The benefit of reducing bytes depends on the level from which they are read and whether that transfer is on the critical path. Conversely, saving memory can be useful even if it does not accelerate the currently fitting configuration.

Server scheduling illustrates this dependency. Sarathi-Serve addresses prefill/decode interference with chunked prefill; DistServe separates phases and accounts for interconnect placement. Their results support evaluating SLO-constrained capacity, not assuming every separated deployment is faster. [Sarathi-Serve](https://arxiv.org/abs/2403.02310), [DistServe](https://arxiv.org/abs/2401.09670).

Include cold starts and repeated launches for intermittent laptop workloads; include sustained operation for server workloads. For cloud experiments, fix instance type and allocated resources, report virtualization and sharing where observable, and measure the workload's cost boundary. Do not use advertised peak FLOPs or list-price arithmetic as a substitute for measured completed work.

## 9. Dataset properties determine where to test

Join each optimization record to the previous [dataset taxonomy](../dataset-properties-2026-10-24/property-taxonomy.json). The strongest falsification cases usually change properties while controlling logical workload size.

- **Sparsity and layout:** distinguish zero fraction from exploitable pattern; include shuffled patterns, metadata, and kernel fallbacks.
- **Skew and cardinality:** test hot versus rare embeddings, uneven experts, class imbalance, and long-tail errors. A mean score can hide a regression on infrequent categories.
- **Sequence length:** sweep both input and actual generated length. Packing, KV memory, quantization, prefix caching, and speculation have different dependencies.
- **Graph degree:** stratify by hubs, isolated nodes, partitions, and feature locality. Sampling can change both cost and accessible evidence.
- **Image geometry:** hold pixel count separately from height/width distribution and fine-detail requirements. Throughput gained by removing detail needs a task gate.
- **Compressibility:** distinguish lossless data representation from lossy preprocessing and model quantization.
- **Locality and reuse:** include cold and warm caches, shuffled requests, repeated prefixes, and skewed item access.
- **Difficulty and routing:** include hard examples, rare languages, low draft acceptance, large activation outliers, and cases requiring long reasoning.

Difficulty itself needs an operational definition. A task with low baseline accuracy may show a small additional loss simply because its score is already near a floor. A saturated easy benchmark likewise has little power to distinguish configurations. Select tests that cover the actual use distribution and known stressors; report baseline headroom.

## 10. A quality gate that can support a decision

This section is a proposed benchmark protocol, not a claimed standard shared by every cited paper.

For a higher-is-better metric, let `d = quality_optimized - quality_baseline`. Choose a practically acceptable loss `delta` before examining final results. Declare empirical noninferiority only when the appropriately constructed lower confidence bound for `d` is above `-delta`. For lower-is-better metrics, reverse the direction. A confidence interval crossing the margin is inconclusive. A nonsignificant difference from zero is not evidence of equivalence.

Use paired evaluation when the same examples are tested. Preserve the dependence structure in uncertainty estimates: multiple questions from one document, multiple seeds for one prompt, and multiple frames from one video are not automatically independent observations. For training, repeat seeds and distinguish variability across trained models from variability across test examples. Cluster resampling or a justified hierarchical analysis may be appropriate; the unit must match the design.

Specify the primary endpoint and required secondary gates. Instruction following, factuality, rare-class recall, numerical calibration, and operational failure rates may be separate constraints. Avoid selecting the most favorable metric after seeing results. If many methods and settings are screened, reserve a final holdout and account for selection or multiplicity in the final claims.

Choose sample size from the margin, observed variability, pairing, and desired power. There is no universal adequate prompt count. A small test with a wide interval should produce “inconclusive,” not “preserved.” Store the interval method and data needed to reproduce it.

For generated content, lock the evaluator and its configuration. Use deterministic tests where available, such as executable code tests or structured-output validation. For subjective evaluations, blind condition labels, randomize presentation order, control length bias, and manually inspect a sample of disagreements. Automated judges can be useful but are themselves measurement instruments with failure modes.

Maintain separate validation stages:

1. **Implementation correctness:** data, masks, sampler, cache identity, gradients, and supported shapes.
2. **Task qualification:** primary and secondary quality gates, including relevant subgroups.
3. **Performance qualification:** repeated timing under declared load, lifecycle costs, memory, energy, and SLOs.
4. **Persistence:** longer training or sustained serving to find delayed numerical instability, cache churn, fragmentation, or thermal changes.

A passed stage does not replace the next. Conversely, a clearly failing configuration should be rejected early to avoid expensive full evaluation. Keep failure evidence in the catalogue because it explains the boundary of usefulness.

## 11. Overhead and break-even calculations

These examples are deliberately hypothetical. They are implemented in [analytical-examples.json](analytical-examples.json) and checked by [the builder](build_catalogue.py). They are not estimates for any named device.

**Setup amortization.** If preparation costs `C` seconds, baseline invocation time is `t0`, and optimized time is `t1`, optimization wins after `N > C/(t0-t1)` calls, assuming `t1 < t0` and no intervening recompilation. At C=120 seconds, t0=20 ms, and t1=12 ms, the break-even point is 15,000 calls. At 1,000 calls total time is 20 versus 132 seconds; at 100,000 it is 2,000 versus 1,320 seconds. Include repeat preparation after revisions or cache eviction.

**Speculation.** Let `a` be mean committed target tokens per cycle, including any valid bonus/correction output. With draft, verification, and coordination time totaling `tc`, a simplified local speedup is `a*t0/tc`. For t0=10 ms, tc=30 ms, and a=4 it is 1.33×; at a=2 it is 0.67×. This is an accounting identity under a constant target-step assumption, not a concurrency model.

**Pipeline limits.** If an optimized stage occupies fraction f of baseline time and accelerates by factor s, the no-overlap Amdahl model gives `1/((1-f)+f/s)`. With f=0.3 and s=4, total speedup is only 1.29×. Overlap and changing bottlenecks require a fuller model; do not add isolated stage savings that occur simultaneously.

**Fallback cascade.** If a cheap stage costs 20 ms and a full fallback costs 100 ms for fraction p of requests, expected serial cost is `20+100p` ms, before routing overhead. It beats always using the full stage only for p<0.8. Passing this cost test says nothing about undetected low-quality outputs. Measure the router's false accepts as well as fallback rate.

**Energy.** A system at 250 W for 10 seconds uses 2,500 J; at 320 W for 7 seconds it uses 2,240 J. Faster execution can reduce energy despite higher power. Conversely, a second device or idle replicas can reverse this. Measure the same boundary and completed useful work.

**Decision under uncertainty.** With an illustrative acceptable loss of 0.5 percentage points, a quality difference interval [-0.4,0.1] passes a strict lower-bound gate; [-0.8,0.1] is inconclusive; [-1.2,-0.7] fails. The intervals are supplied illustrations, not computed confidence intervals from actual model data.

## 12. Combinations require new evidence

Speedups do not multiply reliably because optimizations often remove the same bottleneck. Quantization may reduce the advantage of speculation by making target decoding cheaper. Packing may improve shapes for one kernel while increasing shape diversity for the compiler. Larger batches unlocked by KV compression may improve throughput but worsen tail latency. Sparse kernels can move the bottleneck to operations that are still dense.

Use a small factorial experiment for important pairs: baseline, A, B, and A+B with the same admission rules. Record both the isolated and combined effects. Where effects depend on load, repeat the factorial comparison below saturation and near the SLO boundary. Treat unsupported combinations as explicit catalogue outcomes.

Examples of composition checks:

| Combination | What must be checked again |
|---|---|
| Quantization + exact speculation | Quality against original baseline; distributional guarantee only against actual target; draft acceptance and overhead |
| Packing + checkpointing | Boundary masks, loss normalization, RNG handling, recomputed gradients |
| Quantization + pruning | Joint error and calibration; sparse low-bit kernel support; conversion overhead |
| Compilation + dynamic serving | Shape coverage, recompilation, graph memory, actual scheduler eligibility |
| Prefix reuse + adapters | Cache identity and invalidation; batching and adapter-switch cost |
| Offload + larger batch | Global update semantics, transfer overlap, host memory pressure, time-to-target |
| ANN + reranker + generator | Candidate recall, reranking cost, answer quality, total latency |

For an optimization stack, record every enabled component and revision. A source that validates one component does not validate the stack.

## 13. What to put in the catalogue

Each record needs a reference configuration, transformation, guarantee class, source evidence, measured resource envelope, and a decision. The [blank record](evaluation-record-template.json) separates quality from speed and allows unknowns. It should eventually contain raw-log locations and hashes, not only a hand-written conclusion.

Use these outcome labels: `qualified_win`, `qualified_tradeoff`, `quality_regression`, `performance_regression`, `correctness_failure`, `inconclusive`, `unsupported`, and `not_measured`. A qualified tradeoff may reduce memory while increasing latency, and can still be valuable. Do not hide that choice inside one composite score.

Preserve published evidence separately from local replication. For a source result store the tested model, task, baseline, hardware, batch/load, quality metric, and measurement boundary when inspected. Leave uninspected details unknown. A paper abstract is suitable for identifying a mechanism and reported direction, but not for reconstructing a complete benchmark configuration.

Join each local evaluation to both a bottleneck-transition identifier and dataset-property profile. That makes the catalogue explanatory: it can say that a method wins near a KV-capacity cliff, loses after compute saturation, and fails quality on long multilingual inputs, rather than merely attaching “fast” to a model name.

## 14. Recommended next execution sequence and remaining gaps

The [16 protocols](experiments.md) begin with inexpensive correctness controls and small experiments. First establish exact data, masks, gradients, cache identity, and sampler behavior. Then test compilation amortization, packing, quantization, sparsity, and speculation with small controlled sweeps. Only qualified candidates proceed to long-context, higher-concurrency, and sustained tests. Long-duration training validation remains a separate costly stage.

The evidence is strongest here for transformer systems and numerical precision. Classical ML, vision/audio input reduction, distributed gradient compression, early-exit routing, semantic caches, and hardware-specific NPU paths need further targeted source collection before equally strong deployment recommendations are justified. The proposed tests identify those gaps; they do not pretend that all families have equally mature evidence.

Current documentation may change after this cutoff. The source index records inspected URLs and versions where available, but does not archive complete pages. Before implementation, pin software and kernels and recheck support for the actual device. This package establishes research hypotheses and qualification procedures; it does not certify any machine, model, or optimization stack.
