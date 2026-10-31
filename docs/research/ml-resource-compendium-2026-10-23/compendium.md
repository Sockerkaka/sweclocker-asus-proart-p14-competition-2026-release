# ML resource intensity and bottlenecks

Research synthesis and benchmark design foundation — 23 October 2026

## 1. The organizing conclusion

There is no universally most resource-intensive ML family. There are different expensive resources, different phases, and different definitions of useful work. A large dense language-model training run may dominate total floating-point work. A recommendation model may be harder to fit because its embedding tables dominate memory. A graph network may spend more time gathering irregular data than multiplying matrices. A small interactive model may underuse a large accelerator because each request exposes too little parallel work. A diffusion generator may repeat an expensive network many times for one output.

The appropriate catalogue key is therefore:

**model family × execution phase × workload shape × quality target × software implementation × hardware topology × operating conditions.**

Model name and parameter count belong in that record, but cannot replace it. Published benchmark designs already support this distinction: MLPerf Training measures time to a quality target; AlgoPerf fixes hardware to compare training algorithms; MLPerf Inference defines separate serving scenarios. [MLPerf Training](https://mlcommons.org/benchmarks/training/), [AlgoPerf](https://mlcommons.org/benchmarks/algorithms/), [MLPerf Inference](https://mlcommons.org/benchmarks/inference-datacenter/).

For a useful benchmark programme, maintain four independent views:

1. **Feasibility:** Does the workload fit and execute correctly at all?
2. **Efficiency:** How much time, energy, memory traffic, communication, and money does useful work require?
3. **Quality:** Does the output meet a declared task-specific threshold?
4. **Operational behavior:** What happens under sustained load, concurrency, bursts, interruptions, and changing input sizes?

### Evidence policy

This document is a broad scoping review, not an exhaustive systematic review or meta-analysis. Primary research and official documentation were searched and inspected on the research date. Selected recent studies were checked beyond their abstracts for experimental boundaries. Many other entries summarize abstract-level findings or documented mechanisms; they are candidates for replication, not independently reproduced results.

Labels used below:

- **Experiment:** a result reported by the source's authors. A paper's speedup is relative to its own baseline and setup.
- **Specification:** manufacturer or project documentation; not evidence of delivered application performance.
- **Analysis:** an equation, mechanism, or inference, with its assumptions stated.
- **Proposal:** an experiment recommended for this catalogue; no result is claimed.

Dynamic documentation can change after this date. Freeze paper versions, documentation snapshots, model revisions, package locks, and benchmark rules when implementing cases. Never silently compare results from different benchmark releases.

## 2. What is most intensive, and in which sense?

The following is a mechanistic classification, not a universal numerical ranking. The cited work in subsequent sections supplies experimental examples.

| Resource objective | Workloads likely to expose it | Why the demand grows | What can reverse the ranking |
|---|---|---|---|
| Total training arithmetic | Large dense transformers; large diffusion/vision models; repeated hyperparameter searches | Parameters, training tokens/examples, steps, repeated trials | Better convergence, smaller models trained longer, data quality, sparsity |
| Accelerator capacity | Full fine-tuning; long-context serving; 3D vision; large MoE models | Parameters, gradients, optimizer state, activations, KV cache | Sharding, quantization, checkpointing, offload, architectural changes |
| Memory bandwidth | Low-batch autoregressive decode; embedding lookup; vector operations | Large bytes moved per useful arithmetic operation | Batching, cache locality, quantization, operator fusion |
| Random-access latency | Trees, graph traversals, ANN indexes, sparse embeddings | Irregular dependent accesses and weak spatial locality | Layout, reordering, prefetching, more independent queries |
| Interconnect | Tensor/expert parallel inference; distributed training; sharded embeddings | Frequent collectives, all-to-all exchange, parameter gathering | Better placement, overlap, larger compute chunks, fewer devices |
| Data preparation and I/O | Image/video training; huge tabular datasets; corpus tokenization | Decode, augmentation, decompression, streaming, many small files | Caching, sharding, pre-tokenizing, workers, faster storage |
| Serial latency | Autoregressive generation; agents; simulation-driven RL | Dependent decisions or steps cannot all run concurrently | Speculation, parallel environment instances, block generation |
| Sustained thermal/power demand | Long training or generation on laptops and compact systems | Shared power budgets and heat accumulation | Power caps, cooling, energy-efficient settings, workload scheduling |
| Total experiment cost | AutoML, NAS, ablations, cross-validation, RL post-training | Entire campaigns multiply individually manageable jobs | Early stopping, search allocation, reuse, robust defaults |

An expensive production service can also exceed a training run's lifetime resource cost simply by answering enough requests. The crossover is an accounting question: total inference work divided by training work, using the actual traffic and deployment configuration. It cannot be inferred from model size alone.

## 3. Resource accounting: units, equations, and caveats

### 3.1 FLOPs, FLOP/s, and the roofline

FLOPs are a count of floating-point operations. FLOP/s is a rate. Hardware TOPS may count integer or low-precision operations, sometimes with structured sparsity assumed. Specify whether multiply-add counts as two operations, the dtype, accumulation precision, sparsity convention, and whether a value is theoretical, profiled, or analytically estimated.

For a kernel with work F and traffic Q across a specified memory boundary:

`arithmetic intensity I = F / Q`

`achievable FLOP/s <= min(compute ceiling, effective bandwidth × I)`

`kernel time >= max(F / compute ceiling, Q / bandwidth)`

This is a lower-bound model, not a runtime predictor. Launch overhead, dependencies, occupancy, cache misses, synchronization, and poorly supported instructions can keep a kernel far below both ceilings. A hierarchical roofline distinguishes cache and DRAM boundaries. Use sustained microbenchmark ceilings where possible. [Original Roofline paper](https://escholarship.org/uc/item/5tz795vq), [Nsight Compute profiling guide](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html).

For a pipeline, stages that cannot overlap add; overlapping stages approach the slowest stage's cadence. Do not apply a single global `max()` to a job containing serial CPU preparation, GPU computation, remote retrieval, and checkpointing. Profile the critical path.

### 3.2 Parameter and optimizer storage

The ideal weight-only payload is `P × bits_per_weight / 8` bytes. Quantization metadata, alignment, unquantized tensors, temporary dequantization buffers, and allocator reserve add overhead.

Illustrative decimal sizes, not measured footprints:

| Parameters | FP32 payload | BF16/FP16 payload | INT8 payload | Ideal 4-bit payload |
|---|---:|---:|---:|---:|
| 1 billion | 4 GB | 2 GB | 1 GB | 0.5 GB |
| 8 billion | 32 GB | 16 GB | 8 GB | 4 GB |
| 70 billion | 280 GB | 140 GB | 70 GB | 35 GB |

A common mixed-precision Adam layout has 2 bytes for a low-precision weight, 2 for its gradient, 4 for a master weight, and 8 for two FP32 moments: approximately 16 bytes per parameter before activations and temporary buffers. Actual layouts differ; FP32 gradients, no master copy, quantized states, and sharding change this total. At this illustrative layout, 8B parameters already imply 128 GB of model states. [ZeRO](https://arxiv.org/abs/1910.02054).

Track at least live tensor allocation, allocator-reserved memory, device free memory, process RSS, mapped memory, and host page faults. A checkpoint's file size is not peak runtime memory.

### 3.3 Training compute and scaling laws

For a conventional dense transformer, `training FLOPs ≈ 6 × P × D` is a useful rough estimate, where D is processed training tokens and P is the relevant parameter count. It omits or simplifies attention's sequence-length contribution, embeddings, recomputation, optimizer work, padding, and implementation effects. Do not apply it unchanged to MoE, state-space models, diffusion, or RL pipelines. [Scaling Laws](https://arxiv.org/abs/2001.08361), [Compute-optimal training](https://arxiv.org/abs/2203.15556).

The Chinchilla experiments show that parameter count and training data allocation must be considered together under a compute budget. Their fitted optimum is not a universal prescription for all architectures, data distributions, or lifetime inference costs. Catalogue unique tokens, processed tokens including repeats, non-padding tokens, and tokens used in failed/tuning runs separately.

Training measurements should include time to target quality and quality at a fixed budget. Step/s alone rewards algorithms that take cheap but unproductive steps. Track optimizer time, validation, checkpointing, compilation, and tuning costs as separate components.

### 3.4 Attention and KV cache

For ordinary dense attention, attention work grows approximately quadratically with sequence length during full-sequence processing. FlashAttention avoids materializing the full attention matrix in high-bandwidth memory and reduces traffic; it does not make exact dense attention's arithmetic linear in sequence length. [FlashAttention](https://arxiv.org/abs/2205.14135).

For a conventional full-context transformer cache:

`KV bytes ≈ 2 × layers × live_sequences × cached_tokens × KV_heads × head_dimension × bytes_per_element`

The factor 2 represents keys and values. This expression excludes block padding, metadata, prefix sharing, tensor-parallel replication or partitioning, and temporary buffers. It must be revised for sliding windows, hybrid attention, recurrent state, and compressed latent attention.

Example: 32 layers, 8 KV heads, head dimension 128, BF16, one sequence, and 32,768 cached tokens require 4 GiB of KV payload. Eight such sequences require 32 GiB before weights and workspaces. Replacing eight KV heads with 32 multiplies that payload by four. These are calculated examples, not measurements of a specific checkpoint.

### 3.5 Tokens and latency

Keep these distinct:

| Metric | Definition to record | Frequent ambiguity |
|---|---|---|
| TTFT | Request start to first streamed output token | May include queueing, network, tokenization, prefill |
| Inter-token latency | Time between successive streamed token events | Chunked streaming may group multiple tokens |
| TPOT | Usually decode duration divided by subsequent output tokens | Denominator and first-token handling vary |
| Request latency | Full request submission to completion | Includes output length and non-model work |
| Prefill throughput | Input tokens processed per second | Cached versus newly processed tokens |
| Decode throughput | Accepted output tokens per second | Per-user versus aggregate; excludes prefill? |
| Goodput | Successful work satisfying latency and quality constraints per time | Raw throughput may include unusable late answers |
| Task completion | Correct completed tasks per hour or joule | Includes retries, tools, and failed attempts |

Do not compare token/s across tokenizers as if tokens represent equal text. Preserve token counts and, where useful, bytes or characters, language, prompt template, and completed tasks. Count speculative draft and rejected tokens separately from accepted output. Count reasoning tokens when observable; mark hidden counts unavailable rather than zero. [vLLM serving benchmark documentation](https://docs.vllm.ai/en/latest/cli/bench/serve/), [DistServe](https://arxiv.org/abs/2401.09670).

### 3.6 Energy, cost, and utilization

`energy = integral(power over time)`; `joules per useful item = measured energy / useful completed items`.

Report the measurement boundary: accelerator board, chip rail, package, whole machine at the wall, or facility. Report gross energy and, if useful, idle-subtracted incremental energy, each labeled. TDP and power-supply rating are not measured power. MLPerf Power uses whole-system wall measurements. [MLPerf Inference power methodology](https://mlcommons.org/benchmarks/inference-datacenter/).

For cloud cost, include provisioned accelerator-hours, host allocation, storage, data transfer, startup, idle capacity, failed jobs, and retry time. For owned machines, publish assumptions for amortization, utilization, and electricity separately. No current price ranking is attempted here.

For scaling: `speedup(n) = time(1) / time(n)` and `strong-scaling efficiency = speedup(n) / n`, only when the same workload fits on one device. Otherwise use a declared smallest feasible baseline; do not fabricate one-device results. Weak scaling holds work per device constant and answers a different question.

## 4. Bottleneck taxonomy and diagnostic signatures

Every designation below is a hypothesis until supported by counters, traces, and an intervention.

| ID | Bottleneck | Typical signature | Diagnostic intervention | Potential remedy and its tradeoff |
|---|---|---|---|---|
| B01 | Compute throughput | Large kernels near relevant math ceiling | Precision or tile-size sweep | Lower precision/faster kernels; numerical risk |
| B02 | Device bandwidth | High memory traffic, low arithmetic intensity | Batch or weight-byte sweep | Quantization/fusion/reuse; overhead or quality loss |
| B03 | Capacity | OOM or abrupt spill behavior | Controlled workload-size sweep | Shard/offload/checkpoint; communication or recompute |
| B04 | Random memory latency | Low bandwidth despite many misses | Reorder accesses, vary independent queries | Layout/prefetch/cache; preprocessing cost |
| B05 | Launch/dispatch | Many short kernels and CPU gaps | Replay/compile/fuse | Compilation cost, shape restrictions |
| B06 | Host-device movement | Copies visible on critical path | Resident versus streamed inputs | Pinning/overlap/residency; host-memory pressure |
| B07 | Storage/input | Accelerator waiting for batches | Synthetic resident inputs versus real pipeline | Shards, cache, decode workers; larger caches |
| B08 | CPU/scheduling | Preprocessing or tokenization saturation | Thread and affinity sweep | Tune workers/NUMA; oversubscription risk |
| B09 | Collectives/network | Slow all-reduce/all-to-all/gathers | Topology and message-size sweep | Placement/overlap/parallelism changes |
| B10 | Load imbalance | Unequal expert/rank completion times | Balanced versus skewed workload | Routing/partition changes; quality or migration cost |
| B11 | Thermal/power | Throughput changes with time and clocks | Sustained run, controlled power mode | Cooling/caps; portability and noise tradeoffs |
| B12 | Software fallback | CPU execution or unfused paths | Operator trace and backend check | Supported graph/export; altered implementation |
| B13 | Queueing | Tail latency rises sharply with load | Open-loop arrival-rate sweep | Admission control/replicas; idle cost |
| B14 | Algorithmic convergence | Fast steps but slow time to quality | Matched tuning and quality budgets | Different optimizer/data/model; changed solution |
| B15 | Serialization/dependency | Idle resources between dependent calls | Stage timing and parallel-work variants | Speculation/pipelining; extra work and state |

Low GPU utilization does not uniquely identify a slow CPU. Likewise, high GPU utilization does not prove compute saturation: a memory-bound kernel can keep the device busy. Instrument traffic and timelines. [CUDA best practices](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/), [Nsight Compute](https://docs.nvidia.com/nsight-compute/NsightCompute/index.html).

## 5. Workload family catalogue

The families below are proposed coverage categories. A family can occupy several resource regimes. Representative models are anchors for reproducibility, not claims that they are the latest or best.

### 5.1 Linear models, generalized linear models, and small MLPs

Include logistic regression, ridge regression, sparse linear classification, and shallow MLPs. Large dense batches can use optimized matrix operations; small problems can be dominated by dispatch and conversion. Sparse inputs shift emphasis to memory layout and nonzero distribution. Sweep rows, features, density, conditioning, batch size, and solver. Compare training plus preprocessing separately from repeated prediction. Quality gates should include loss or prediction accuracy; convergence tolerance must match.

These are valuable negative controls: a powerful GPU need not improve a workload whose total CPU execution is shorter than transfer and initialization. Treat that as a useful result rather than a failed benchmark.

### 5.2 Decision trees, random forests, and boosted trees

Random forests expose independent-tree parallelism, branching, feature access, and memory replication. Boosted trees add sequential dependence between boosting rounds, although construction inside a round can be parallel. Histogram algorithms replace expensive split searches with binned statistics; bin count, feature width, depth, and sparsity matter.

XGBoost documents compressed ELLPACK storage and warns that irregular row lengths can reduce its memory efficiency. Histogram memory grows with features, bins, and tree nodes. Thus two datasets with identical nonzero counts can have different footprints. [XGBoost GPU documentation](https://xgboost.readthedocs.io/en/stable/gpu/).

Experiments should distinguish parsing, binning/quantization, fitting, prediction, and explanations. Include skewed sparse row lengths, categorical cardinality, missing values, and feature correlation. Compare quality-matched CPU and GPU implementations rather than assuming identically named settings yield identical trees. [XGBoost paper](https://arxiv.org/abs/1603.02754), [LightGBM paper](https://papers.neurips.cc/paper_files/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html).

### 5.3 Kernel methods and Gaussian processes

Exact dense Gaussian-process factorization typically requires quadratic storage and cubic factorization work in the number of observations, making sample count more important than model-file size. Kernel SVM cost depends strongly on solver behavior and dataset difficulty; scikit-learn warns that SVC fit time scales at least quadratically with sample count. Include approximate kernel maps, inducing-point/iterative GP methods, and linear baselines, but mark them as algorithm changes. [Gaussian processes](https://scikit-learn.org/stable/modules/gaussian_process.html), [SVC documentation](https://scikit-learn.org/stable/modules/generated/sklearn.svm.SVC.html).

Sweep observations, dimensions, kernel type, numerical precision, conditioning, cache budget, and tolerance. Measure predictive error and uncertainty quality where relevant. An approximate solver reaching a weaker tolerance is not an equivalent speedup.

### 5.4 Clustering, decomposition, and nearest-neighbor search

K-means distance computation, PCA/SVD, and exact kNN provide different mixes of matrix multiplication, reductions, and memory traversal. ANN methods add index-build time, capacity, random access, compression, and recall tradeoffs. Include exact search, an inverted-file/product-quantized index, and a graph index as distinct implementations. [FAISS foundational GPU search experiments](https://arxiv.org/abs/1702.08734).

Sweep dataset size, vector dimension, number of clusters, query batch, index parameters, distribution shift, and target recall. Publish build time, index bytes, update cost, p50/p99 search latency, and recall. A smaller index can improve cache residency even if it requires more computation.

### 5.5 CNN classification and detection

CNNs cover dense convolution, depthwise convolution, normalization, activation, and image decoding. Parameter count alone misses activation size and spatial resolution. A compact depthwise model can have fewer FLOPs yet poorer accelerator utilization than a larger dense convolution at the tested shape.

Use ResNet-style and mobile/depthwise models as complementary anchors; add detection with variable image sizes and post-processing. Sweep resolution, batch, channel layout, precision, and host augmentation. Separate device-resident tensor timing from JPEG-to-prediction timing. PyTorch recommends asynchronous loading, fusion, and suitable memory layouts, while noting that tuning choices depend on the workload. [PyTorch tuning guide](https://docs.pytorch.org/tutorials/recipes/recipes/tuning_guide).

### 5.6 Segmentation and volumetric models

U-Net-style networks with high-resolution skip connections can be activation-heavy. Three-dimensional volumes grow rapidly with spatial extent: doubling each axis multiplies voxel count by eight. Patch training, checkpointing, reduced precision, sliding-window inference, and stitching all warrant separate cases.

Use 2D segmentation plus a KiTS19-style 3D U-Net task. Report Dice/IoU with inference patch overlap and post-processing fixed. Time-to-volume is more interpretable than patch/s alone. Historical MLPerf coverage provides a reproducible 3D segmentation anchor. [MLPerf Training workload history](https://mlcommons.org/benchmarks/training/).

### 5.7 Transformer encoders and embeddings

BERT-style encoders, sentence embeddings, and rerankers often process many tokens in parallel. Sequence-length distribution and padding waste can outweigh modest parameter differences. Cross-encoders multiply work by query-document candidate count. Compare bucketing, packed sequences where semantically valid, pooling, and quantization at matched retrieval/classification quality.

For retrieval, use both relevance and systems metrics. A fast embedding model may produce a poor index; a strong reranker may dominate query latency when applied to too many candidates. [BEIR](https://arxiv.org/abs/2104.08663).

### 5.8 Dense autoregressive language models

Separate load, tokenization, prefill, decode, cache management, and serving queue. Large prefills often provide compute-intensive matrix work. Low-batch decode often repeatedly reads weights with insufficient arithmetic to saturate compute. At long context, KV traffic becomes substantial; at larger batch sizes, compute and capacity can take over. These are tendencies, not universal phase labels. [Sarathi-Serve](https://arxiv.org/abs/2403.02310), [DistServe](https://arxiv.org/abs/2401.09670).

Test model scale, prompt length, output length, concurrency, KV precision, shared-prefix rate, and quantization format independently. Keep a batch-one interactive track and a server goodput track. Measure accuracy after every precision or architecture change.

### 5.9 Sparse mixture-of-experts models

Store total parameters and active parameters separately. Sparse activation reduces per-token arithmetic but does not make all inactive experts disappear from memory. Expert dispatch introduces all-to-all traffic, uneven loads, and small grouped matrix multiplications. Larger concurrent batches can activate a wider expert set and change effective weight traffic.

DeepSeek-V3 is a concrete example: its report describes 671B total parameters and 37B activated per token, using FP8 and communication-aware system design. Its 2.788 million H800 GPU-hours cover the reported training run, not all preceding R&D and ablations. This is author-reported system-scale evidence, not a transferable price estimate. [DeepSeek-V3](https://arxiv.org/abs/2412.19437).

Test routing skew, experts per token, expert placement, dispatch/combine time, and per-rank imbalance. Compare parallelism strategies at fixed quality and include offloaded experts for capacity-limited devices. Pruning experts changes the model and requires a separate quality gate.

### 5.10 State-space, recurrent, linear-attention, and hybrid models

Mamba demonstrates that alternative sequence backbones can change sequence-length scaling and inference state requirements. The original work reports linear sequence scaling and improved inference throughput in its evaluated settings. This does not imply universal superiority at equal quality or on every backend. [Mamba](https://arxiv.org/abs/2312.00752).

Compare persistent-state size, long-sequence prefill, streaming update latency, and task quality. Hybrid architectures need layer-specific accounting; a constant-size recurrent state does not remove caches in their attention layers. Include backend maturity and scan-kernel availability as independent factors.

### 5.11 Image and video diffusion / flow models

Generation repeats denoising or flow-network evaluations. Resolution, latent patch count, temporal frames, guidance, sampler, and number of function evaluations determine work. With global attention, more image/video tokens can increase attention cost faster than raw pixels or frame count; architectural factorization changes this relationship.

Separate text encoder, denoiser/transformer, VAE decode, and video encode. Report latency per image or clip, frames and resolution, peak memory, energy, and quality/diversity. Fewer steps and distilled checkpoints are algorithmic quality-speed tradeoffs. DPM-Solver demonstrates high-quality generation in 10–20 function evaluations in its studied settings. [DPM-Solver](https://arxiv.org/abs/2206.00927).

### 5.12 Diffusion language models

These require their own inference category: generated output tokens, denoiser token evaluations, and forward passes are different quantities. Blockwise refinement exposes more parallelism but repeats work and changes streaming behavior.

The 2026 DiffusionGemma report evaluates FP8 inference on one H100 at batch one and reports roughly 1,500 output tokens/s. Its headline TPS excludes prefill. Its concurrency experiments show autoregressive throughput becoming competitive at moderate batch sizes around 32 in that setup. Catalogue time to first usable block, complete-response latency, refinement count, quality, and concurrency. This is recent author-reported evidence, not a device-independent speedup. [DiffusionGemma, sections 6–7](https://arxiv.org/html/2608.00146v1).

### 5.13 Recommendation and embedding-table systems

DLRM-like models combine dense networks with large embedding tables and sparse lookup. Capacity, random access, table placement, and skew can dominate. Popular items may fit in cache while rare-item requests miss; uniform synthetic IDs can therefore misrepresent production behavior. [DLRM](https://arxiv.org/abs/1906.00091).

Sweep cardinality, embedding dimension, tables, multi-hot lengths, hot-set size, Zipf-like skew, and update rate. Measure lookup and dense stages separately, quality by AUC/log loss, and end-to-end tail latency. Table quantization and tiered storage are promising but need cold-cache and distribution-shift tests.

### 5.14 Graph neural networks

Graph sampling, feature gathering, sparse aggregation, and dense transforms stress different resources. Degree distributions, edge ordering, feature width, neighborhood fan-out, and partition cuts matter more than graph size alone. A small-parameter GNN can be data-intensive.

Use OGB's arxiv, products, and papers100M as scale anchors; preserve their official splits. The largest is a server/storage-scale case, not a default laptop download. Compare full-batch, neighbor-sampled, and partitioned training with quality and sampled work recorded. [Open Graph Benchmark datasets](https://ogb.stanford.edu/docs/nodeprop/).

### 5.15 Speech, audio, multimodal models, and forecasting

Speech combines decoding/resampling, variable sequence length, encoder work, and sometimes autoregressive text decoding. Report real-time factor (processing seconds/audio seconds), first partial result, final latency, and word error rate. Use fixed audio durations and a realistic duration distribution. LibriSpeech is a historical MLPerf speech anchor. [MLPerf workload history](https://mlcommons.org/benchmarks/training/).

Multimodal workloads add image crops, frames, audio tokens, and modality encoders before language generation. Two equal-length textual prompts can have radically different resource costs. Log decoded media dimensions and the actual model token expansion.

For forecasting, compare linear, recurrent/state-space, and transformer models across history length, horizon, variables, and missingness. Preserve time-based splits and measure error as well as latency. These are proposed category extensions, not a claim that one family always wins.

### 5.16 Reinforcement learning and post-training

Classical RL can bottleneck in simulation rather than policy learning. Replay capacity, replay sampling, and updates per collected transition affect both systems behavior and learning. [Experience-replay experiments](https://arxiv.org/abs/2007.06700).

LLM post-training adds generation rollouts, reward/verifier evaluation, policy updates, optional reference/value models, and weight synchronization. Long-tail rollout lengths produce stragglers. A single training-step FLOP number misses much of the workload. Benchmark rollout tokens, accepted trajectories, verifier time, policy-update time, task success, and full cycle duration. MLPerf's current training page includes post-training workloads, indicating that this phase now merits explicit standardized coverage. [MLPerf Training](https://mlcommons.org/benchmarks/training/).

### 5.17 Scientific ML and precision-sensitive workloads

Neural operators, physics-informed networks, molecular models, and differentiable simulators introduce FFTs, higher-order derivatives, sparse geometry, and sometimes FP64 requirements. Tensor-core low-precision marketing numbers may be irrelevant to the critical operation.

PDEBench supplies an extensible scientific-ML benchmark with different PDEs, boundary conditions, and parameter distributions. Proposed sweeps should include grid size, rollout length, derivative order, precision, and physical/relative error. [PDEBench](https://github.com/pdebench/PDEBench).

### 5.18 Entire pipelines and experiment campaigns

RAG includes ingestion, chunking, embedding, index build, query retrieval, reranking, prompt assembly, and generation. Agents add tool calls and repeated turns. AutoML and cross-validation multiply work and can over-subscribe CPU threads or replicate data. scikit-learn explicitly documents nested parallelism hazards. [Parallelism documentation](https://scikit-learn.org/stable/computing/parallelism.html).

Treat preprocessing, explanations such as SHAP, validation, checkpoint serialization, and restart as first-class workloads. The practical resource question is often “How soon can I obtain a trustworthy result?” rather than “How fast is one model forward pass?”

## 6. Hardware and deployment catalogue

### 6.1 HBM, GDDR, DDR, LPDDR, and unified memory

HBM is itself a type of DRAM; “HBM versus RAM” is usually shorthand for accelerator HBM versus CPU-attached DDR/LPDDR. Three questions must remain separate: how much memory exists, how quickly the relevant processor can access it, and how the software exposes it.

| Memory or access arrangement | Main property to catalogue | Typical experimental consequence |
|---|---|---|
| On-chip registers and SRAM/cache | Small, close to execution units | Tiling and reuse can eliminate expensive external traffic |
| Accelerator HBM | High external-memory bandwidth, finite capacity | Suits high-throughput compute and bandwidth-heavy workloads if they fit |
| Discrete GPU GDDR | Dedicated GPU memory and product-specific bandwidth | Local performance can be strong; overflow to host changes the access path |
| CPU DDR | Capacity, channel count, NUMA placement | Important for trees, graphs, preprocessing, and offload |
| Shared LPDDR/unified physical memory | CPU/GPU share a pool and memory controllers | Can avoid copies and expand feasible model size; contention remains |
| Software-managed or managed virtual memory | Unified addressability or migration | Does not necessarily mean one physical pool or equal-speed access |
| NVMe-backed offload | Large storage capacity, slower access path | Can make a workload feasible while substantially increasing latency |
| Remote memory/model shards | Capacity spread across machines | Network latency, bandwidth, topology, and collectives enter critical path |

A shared address space is not infinite bandwidth. More capacity may allow a 70B quantized model to run locally while a smaller model on a faster discrete GPU remains more responsive. Conversely, a high-bandwidth GPU that cannot fit the workload may lose badly once repeated host transfers are required. This is an analytical consequence of capacity and bandwidth constraints, not a product ranking. [CUDA memory guidance](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/), [MLX unified-memory documentation](https://ml-explore.github.io/mlx/build/html/index.html).

### 6.2 CPU-only desktops and workstations

Record physical and logical cores, vector ISA, memory channels actually populated, RAM speed, cache sizes, NUMA layout, thread pools, and CPU affinity. Core count alone cannot predict memory-bound performance. Test physical cores versus SMT, one socket versus multiple sockets, and bounded thread counts.

Classical ML, small inference, data cleaning, tokenization, and ANN are important CPU tracks. Compare cold and warm cache, single-query and batched execution, and BLAS/OpenMP settings. Avoid nesting a full thread pool inside each parallel search worker. [scikit-learn parallelism](https://scikit-learn.org/stable/computing/parallelism.html).

### 6.3 Laptops with discrete GPUs

Laptop GPU names do not specify sustained performance. Record OEM model, configured power limits, AC/battery mode, fan profile, ambient temperature, cooling position, shared CPU/GPU power behavior, and display load. Measure a short burst and a sustained interval after thermal behavior stabilizes.

Proposed paired experiments: GPU-resident computation alone versus the same computation with CPU data augmentation; plugged-in balanced versus performance mode; one cold run versus repeated workloads; memory-resident versus offloaded model. CPU and GPU sharing cooling capacity can make the combined pipeline behave differently from isolated microbenchmarks. These are hypotheses to measure on each chassis, not assumed outcomes.

### 6.4 Desktop discrete GPUs and multi-GPU workstations

Record exact GPU SKU, VRAM, driver, clock/power settings, PCIe generation and negotiated lane width, host RAM, slot topology, peer access, and whether devices communicate directly or through host memory. Two cards do not automatically behave like one larger memory pool.

Use independent replicas when throughput is the objective and the model fits per device. Compare sharding only when capacity or latency justifies it. Tensor parallelism can add frequent synchronization; splitting a small model across PCIe devices may increase latency. Capture transfers and collectives to identify the crossover.

### 6.5 DGX Spark and RTX Spark are separate entries

**Specification:** NVIDIA lists DGX Spark with coherent LPDDR5X memory, 273 GB/s memory bandwidth, Arm CPU, Blackwell GPU, DGX OS, and ConnectX networking. The advertised 1 PFLOP figure is theoretical FP4 with sparsity. It must not be read as dense BF16 training throughput. [DGX Spark specifications](https://www.nvidia.com/en-us/products/workstations/dgx-spark/).

**Specification:** NVIDIA's RTX Spark page lists Windows 11 configurations, including laptop power ranges of 45–80 W and a 140 W desktop configuration, with memory capacity dependent on configuration. The top configurations advertise up to 128 GB unified memory. Record the actual OEM device and supported runtime rather than borrowing DGX Spark results. [RTX Spark specifications](https://www.nvidia.com/en-gb/products/rtx-spark/specifications/).

**Analysis:** With a hypothetical dense model requiring 35 GB of weight reads per generated token, 273 GB/s provides an idealized weight-streaming ceiling of about 7.8 tokens/s at batch one. This deliberately excludes KV traffic, other operations, cache effects, and quantization overhead. It does not apply to every 70B-labelled model, especially MoE, and is not a measured Spark result. It illustrates why capacity and FP4 peak arithmetic cannot establish decode speed.

Proposed Spark tests should include large-model fit, prompt versus decode behavior, sustained thermals, CPU/GPU contention, native Arm package compatibility, quantized-kernel availability, and host/device allocation limits. On multi-node DGX Spark, separately measure network collectives and actual model scaling. The physical link's nominal bit rate is not model-level payload throughput.

### 6.6 Apple Silicon and other unified-memory PCs

Use MLX and other supported backends as distinct implementation tracks. Record shared physical capacity, usable accelerator allocation, memory pressure, swap, compilation, and CPU/GPU contention. Benchmark native paths separately from translated or fallback paths. MLX's documentation explicitly describes unified memory and lazy execution; synchronization matters for timing. [MLX](https://ml-explore.github.io/mlx/build/html/index.html).

For AMD integrated/discrete systems, check the exact GPU, OS, and runtime release in the supported stack. Do not infer ROCm compatibility from branding alone. [AMD ROCm guidance](https://www.amd.com/en/products/software/rocm.html).

### 6.7 NPUs and specialized accelerators

Catalogue supported operations, quantization schemes, maximum/static shapes, dynamic-shape handling, host fallback, and transfer boundaries. A high TOPS NPU can still be unsuitable for the small dynamic operations in a particular decode implementation.

A 2026 mobile study evaluates four Snapdragon smartphones across three generations. It finds large framework-dependent gaps and a prefill/decode split, with CPU decode advantages in its tested implementations. This is evidence for testing fallback and phase-specific behavior; it is not a conclusion about all laptop NPUs. [NPU study, hardware and methodology](https://arxiv.org/html/2607.05475v2).

TPUs require their own shape and compilation tracks. Google's guide documents padding, input starvation, and matrix-unit shape considerations. Use the guidance for the specific TPU generation; do not transplant an old core-count or tiling rule to a newer device. [Cloud TPU performance guide](https://docs.cloud.google.com/tpu/docs/performance-guide?hl=en).

### 6.8 HBM servers and tightly connected accelerator nodes

HBM accelerators combine high bandwidth with large compute capability, but their benefit still depends on local batch, shape, precision, and data supply. NVIDIA's Hopper architecture documentation distinguishes HBM and high-speed interconnect features; use the actual device variant when comparing specifications. [Hopper architecture](https://developer.nvidia.com/blog/nvidia-hopper-architecture-in-depth/).

Test data parallelism, tensor parallelism, pipeline parallelism, expert parallelism, and parameter-state sharding separately. Data parallelism replicates the model; tensor parallelism partitions operations; pipeline parallelism introduces bubbles; expert parallelism exchanges tokens; state sharding reduces duplication but adds gathers and reductions. Their best combination depends on topology and workload.

### 6.9 Cloud and distributed clusters

Cloud changes provisioning and topology, not the underlying laws of computation. Record instance SKU, accelerator count, local versus network storage, placement, network fabric, dedicated/shared tenancy, region, software image, and whether clocks/power settings are controllable.

Test fixed-workload strong scaling, fixed-work-per-device weak scaling, and independent replica scaling. Add startup and model-load time, checkpoint restart, and controlled interruption recovery as separate scenarios. Tail latency and cost can deteriorate even when aggregate throughput improves.

For multi-node training, measure exposed communication, overlap, per-rank imbalance, and checkpoint bandwidth. For serving, compare replication with model sharding at equal quality and SLO. A cluster can be throughput-efficient while inefficient for one user's request.

## 7. What mitigation experiments actually establish

The following results are **author-reported experiments**. They are not multiplied together, pooled across incompatible workloads, or presented as expected gains on the user's machine.

| Research / date | Reported result or mechanism | Boundary that matters | Catalogue experiment |
|---|---|---|---|
| [FlashAttention, 2022](https://arxiv.org/abs/2205.14135) | Reduced memory traffic; paper reports 15% BERT-large end-to-end speedup and larger gains on other tasks | Historical baselines; exact attention arithmetic remains quadratic | Attention implementation × sequence length, with end-to-end and kernel timing |
| [FlashAttention-3, NeurIPS 2024](https://papers.neurips.cc/paper_files/paper/2024/file/7ede97c3e082c6df10a8d6103a2eebd2-Paper-Conference.pdf) | H100 attention speedups of 1.5–2×; conference abstract reports BF16 up to 840 TFLOP/s | Hardware-specific kernel result; differs from earlier preprint numbers | Pin paper/code version and compare supported shapes/dtypes |
| [PagedAttention, 2023](https://arxiv.org/abs/2309.06180) | vLLM paper reports 2–4× serving throughput at comparable latency | Contemporary FasterTransformer/Orca baselines, workload-dependent | Fragmentation, live lengths, concurrency, shared prefixes |
| [DistServe, 2024](https://arxiv.org/abs/2401.09670) | Up to 7.4× request rate or 12.6× tighter SLO in studied configurations | Disaggregated setup, allocation, placement, and latency constraints | Co-located versus split prefill/decode including KV transfer |
| [Sarathi-Serve, 2024](https://arxiv.org/abs/2403.02310) | Chunked prefill addresses interference with ongoing decode | Scheduler tradeoff; workload mix matters | Prompt mixtures, chunk sizes, TTFT and inter-token tails |
| [Speculative decoding, 2023](https://arxiv.org/abs/2211.17192) | 2–3× acceleration for tested T5-XXL setup | Draft quality/cost and exact verification algorithm | Draft length/acceptance/concurrency sweep; count wasted work |
| [GPTQ, 2023](https://arxiv.org/abs/2210.17323) | Reports about 3.25× A100 and 4.5× A6000 inference speedups over FP16 | Specific quantization, kernels, models, and baseline | Quality, calibration, prefill/decode separately |
| [AWQ, 2023–2026 revision](https://arxiv.org/abs/2306.00978) | TinyChat reports over 3× speedup versus HF FP16 in tested settings | Software fusion and weight packing contribute alongside quantization | Compare format and kernel implementation, not bits alone |
| [QLoRA, 2023](https://arxiv.org/abs/2305.14314) | Demonstrates 65B adapter fine-tuning on one 48 GB GPU | Frozen quantized base and low-rank trainable adapters; not full training | Full fine-tuning versus LoRA versus QLoRA, matched task quality |
| [ZeRO, 2019–2020](https://arxiv.org/abs/1910.02054) | Sharding redundant states enables much larger training configurations | Communication and parallelism configuration are part of result | Capacity and step time versus shard level/device count |
| [LightGBM, 2017](https://papers.neurips.cc/paper_files/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html) | Reports over 20× training acceleration in some comparisons through sampling/bundling | Historical baseline and data characteristics | Feature exclusivity, density, sample strategy, time-to-quality |
| [FAISS, 2017](https://arxiv.org/abs/1702.08734) | GPU nearest-neighbor implementation reports 8.5× versus prior GPU baseline | Particular search kernels and hardware generation | Exact/approximate search at matched recall and query load |
| [AlgoPerf inaugural results, 2024](https://mlcommons.org/2024/08/mlc-algoperf-benchmark-competition/) | Distributed Shampoo and Schedule-Free AdamW won different tuning tracks | Track rules and tuning budgets differ | Fixed hardware; count search budget and wall-clock to target |

### Recent research signals, checked through 23 October 2026

These entries deserve replication priority. A recent preprint's novelty does not establish that its conclusion is general.

| Source | Finding relevant to the catalogue | Interpretation and limitation |
|---|---|---|
| [Energy efficiency across open-weight LLMs, October 2026 preprint](https://arxiv.org/html/2610.14389v1) | 86 checkpoints, seven benchmarks, six hardware platforms; generated-token counts misorder some energy comparisons | Measure energy and quality jointly. Its primary accelerator measurements are not whole-system wall energy; serving regime matters |
| [AlgoPerf V1, October 2026 preprint](https://arxiv.org/abs/2610.13036) | Schedule-Free AdamW ranks first among 13 submissions in the reported self-tuning track; step efficiency and wall time diverge | Include optimizer overhead and fixed tuning rules. Does not name a universal best optimizer |
| [Mobile NPU study, October 2026 revision](https://arxiv.org/html/2607.05475v2) | Framework, operator coverage, thread configuration, and invocation overhead materially affect mobile inference | Snapdragon phone results motivate laptop-NPU tests but do not substitute for them |
| [CAP MoE placement/pruning, July 2026 preprint](https://arxiv.org/abs/2607.05116) | Reports 1.23–1.86× throughput gains over stated placement baselines | Placement and lossy pruning must be evaluated separately; quality budget must be explicit |
| [EMO progressive MoE training, May 2026 preprint](https://arxiv.org/abs/2605.13247) | Expands expert capacity through training to improve wall-clock efficiency | Changes the training schedule/architecture trajectory; compare total time-to-quality |
| [Diffusion optimizer benchmark, September 2026 preprint](https://arxiv.org/abs/2609.23055) | Seven optimizers over four formulations; winner depends on task; equal search protocol and three-seed retraining | Optimizer choice needs measured time, quality, and tuning budget rather than inherited defaults |
| [Few-step diffusion language generation, September 2026 preprint](https://arxiv.org/abs/2609.33947) | Sampler configuration can substantially change apparent progress; perplexity improvements need not imply quality improvements | Benchmark the deployed generator, sampling settings, and output diversity together |
| [MLPerf Inference v6.1, September 2026](https://mlcommons.org/2026/09/mlperf-inference-v6-1-results/) | Adds end-to-end RAG and edge agentic coverage, with newer serving methodology | Include complete workflows and versioned rules; do not treat a local mini-suite as compliant MLPerf |

### Where optimizations can fail

The table below is analytical guidance for controlled experiments, not a list of universal regressions.

| Optimization | Resource it can save | New expense or failure mode |
|---|---|---|
| Weight quantization | Capacity and weight traffic | Dequantization, unsupported kernels, quality loss; KV may still dominate |
| KV quantization | Cache capacity and bandwidth | Quant/dequant overhead, long-context accuracy degradation |
| Activation checkpointing | Training activation memory | Recomputed operations; effect depends on batch increase made possible |
| CPU/NVMe offload | Device capacity | Transfers, paging, CPU contention, storage traffic |
| Gradient accumulation | Required microbatch memory | Repeated launches; not identical to larger batches for all layers |
| Larger batches | Weight reuse and utilization | KV/activation memory, queueing latency, altered training dynamics |
| Fusion / compile / graph replay | Launches and intermediate traffic | Startup, shape specialization, graph breaks, additional memory |
| Structured sparsity | Supported arithmetic/traffic | Pruning quality and format constraints |
| Unstructured sparsity | Potentially fewer nonzeros | Indices, irregular accesses, weak dense-kernel utilization |
| Distillation | Smaller or fewer-step deployment | Teacher-generation and student-training cost, capability differences |
| Speculative decoding | Serial target-model invocations | Draft model and rejected work; high-load benefits may shrink |
| Prefix caching | Repeated prefill | Cache capacity, eviction, routing/locality dependence |
| Disaggregated prefill/decode | Phase interference | KV transport and independently provisioned pools |
| Sharding | Replicated state/capacity | Communication, synchronization, imbalance |
| Better optimizer | Steps or samples to quality | More costly steps and states; tuning can dominate |
| Data compression/sharding | Storage traffic and file overhead | CPU decompression and changed access patterns |

One particularly testable counterexample comes from XGBoost's external-memory documentation: moving work out of device memory can make transfer paths central to performance, and in-core training can be substantially faster. Memory-saving techniques should therefore be classified as enabling feasibility, improving speed, or both—not automatically the latter. [XGBoost external-memory documentation](https://github.com/dmlc/xgboost/blob/master/doc/tutorials/external_memory.rst).

## 8. Dataset catalogue: choose properties, then names

Dataset names anchor reproducibility. Properties explain hardware behavior. Each real dataset should be paired with a synthetic generator that isolates one relevant property, plus a validation task that catches quality degradation. Synthetic data alone cannot validate convergence or deployment usefulness.

| Dataset family / candidate anchors | Properties to record and vary | Useful benchmark purpose | Quality or validity condition |
|---|---|---|---|
| Synthetic dense/sparse tables; documented public tabular tasks | Rows, columns, dtype, nonzeros, correlation, missingness, categories, skew | Linear models, forests, boosting, parse/bin cost | Held-out task metric; generator seed and distribution |
| Criteo-style click logs / DLRM data | Cardinality, hot IDs, multi-hot lengths, dense features | Embedding capacity, random access, sharding | AUC/log loss; fixed temporal/data split |
| ImageNet / smaller fixed image subsets | Resolution, encoded size, class balance, augmentation | Classification compute versus decoding | Top-1/Top-5, fixed preprocessing |
| COCO / Open Images | Image dimensions, object counts, aspect ratios | Detection, dynamic shapes, post-processing | mAP with identical evaluation recipe |
| KiTS19 or comparable licensed volumes | Volume dimensions, voxel spacing, patch/overlap | 3D activation memory and storage | Dice, stitching and post-processing fixed |
| C4 or fixed licensed text corpus shards | Tokens, duplicates, language, packing, length distribution | Training data and preprocessing | Loss/perplexity on held-out fixed data |
| LongBench / LongBench v2 / LongBench Pro | Length, task, distractors, evidence location, language | Long-context cost and useful retention | Official metrics; no silent truncation |
| BEIR subsets such as SciFact or NFCorpus | Corpus/query lengths, relevance, domain | Retrieval, embedding, reranking, RAG | nDCG/recall; frozen corpus and judgments |
| SIFT/GIST-style vectors or fixed embeddings | Dimension, cardinality, clustering, query distribution | Exact/approximate nearest neighbors | Recall against exact ground truth |
| OGB arxiv/products/papers100M | Nodes, edges, degree distribution, features, split | GNN sampling/gather/partition scaling | Official split and evaluator |
| LibriSpeech | Duration, sample rate, speech/noise conditions | ASR and audio pipeline | WER and real-time factor |
| Fixed licensed image/video prompt suite | Resolution, frames, motion, prompts, seeds | Diffusion/flow and video pipeline | Quality/diversity plus task success |
| PDEBench | Grid, PDE type, boundary/initial conditions, horizon | FFTs, derivatives, scientific accuracy | Relative/physical error, rollout stability |
| Fixed simulated-control environments | Environment complexity, observations, parallel instances | RL simulator versus learner bottleneck | Return/success over multiple seeds |
| Fixed coding/reasoning task suite | Output budget, difficulty, retries, tool execution | Agent and reasoning cost per solved task | Executed correctness or declared evaluator |

Source anchors: [MLPerf datasets and workload history](https://mlcommons.org/benchmarks/training/), [DLRM](https://arxiv.org/abs/1906.00091), [LongBench](https://arxiv.org/abs/2308.14508), [LongBench v2](https://arxiv.org/abs/2412.15204), [LongBench Pro](https://arxiv.org/abs/2601.02872), [BEIR dataset card](https://huggingface.co/datasets/BeIR/beir/blob/main/README.md), [OGB](https://ogb.stanford.edu/docs/nodeprop/), [PDEBench](https://github.com/pdebench/PDEBench), [FAISS experiments](https://arxiv.org/abs/1702.08734).

### Required dataset metadata

Store source/revision, checksum, license/access conditions, downloaded and expanded sizes, preprocessing recipe, train/validation/test split, subset definition, and caching state. Also record properties actually seen by the model: token lengths after tokenization, padded lengths, resized image dimensions, sampled graph size, encoded categorical cardinalities, and compressed representation sizes.

For sparse data, include maximum/mean row length, not just density. For text, include p50/p90/p99/max lengths and input-output correlation. For graphs, include high-degree tails. For recommendation, include popularity skew. For video, include frame sampling and codec. For cloud, include data locality relative to the accelerator.

Dataset scale tiers should be measured in **runtime working set**, not download size alone. A compressed corpus, a graph converted to multiple adjacency formats, or a table expanded by one-hot encoding can grow substantially before the model sees it.

## 9. Libraries, runtimes, and benchmark tools

Software is an experimental dimension. Store exact versions and build flags; verify the executed backend rather than the requested device name.

| Tool or stack | Role in the programme | What must be checked |
|---|---|---|
| PyTorch and profiler | Common model implementations and operator timelines | Synchronization, compile mode, graph breaks, allocator counters |
| JAX/XLA | Compiled training and accelerator execution | Compilation versus execution; shape specialization |
| scikit-learn | CPU classical-ML baseline | Solver, BLAS/OpenMP/joblib threads, tolerances |
| XGBoost / LightGBM | Histogram tree learning | Bin construction, device path, sparse layout, quality |
| llama.cpp / llama-bench | Local quantized LLM prompt/decode testing | Backend, thread count, offloaded layers, context, quant format |
| vLLM | Serving/concurrency experiments | Scheduler, KV policy, request arrival process, SLO metrics |
| SGLang | Structured multi-call and shared-prefix serving candidate | Cache reuse and structured-output behavior; pin implementation |
| ONNX Runtime execution providers | Cross-device exported inference | Supported operator assignment and fallback |
| MLX | Apple-platform native experiments | Lazy evaluation and synchronization; shared-memory pressure |
| CUDA / cuBLAS / cuDNN / TensorRT family | NVIDIA accelerated operations and inference | Precision, hardware support, engine build, tactic selection |
| ROCm / HIP stack | AMD GPU execution | Exact hardware/OS/framework compatibility |
| FAISS | Vector index construction and search | Recall, index type, CPU/GPU residency |
| PyG or DGL via OGB | Graph tasks | Sampling backend and feature transfer |
| MLPerf Training / Inference | Standardized reference methodology | Exact release rules, quality, load generation, compliance |
| AlgoPerf | Optimizer/training-algorithm comparisons | Fixed hardware, tuning rules, time-to-target |
| Nsight Systems / Compute and platform equivalents | Timeline and kernel diagnosis | Profiling overhead, counter availability, permissions |

Verified documentation entry points: [PyTorch tuning](https://docs.pytorch.org/tutorials/recipes/recipes/tuning_guide), [llama-bench](https://github.com/ggml-org/llama.cpp/tree/master/tools/llama-bench), [vLLM bench serve](https://docs.vllm.ai/en/latest/cli/bench/serve/), [ONNX Runtime providers](https://onnxruntime.ai/docs/execution-providers/), [MLX](https://ml-explore.github.io/mlx/build/html/index.html), [ROCm](https://www.amd.com/en/products/software/rocm.html), [SGLang paper](https://openreview.net/attachment?id=VqkAKQibpq&name=pdf), [Nsight Compute](https://docs.nvidia.com/nsight-compute/NsightCompute/index.html).

Tool availability is not a guarantee that the chosen model, quantization, or shape is accelerated. The catalogue should explicitly distinguish native acceleration, partial fallback, unsupported configurations, and numerical failures.

## 10. Benchmark architecture: six complementary layers

### Layer 0: capability and environment qualification

Enumerate hardware and topology, memory limits, software versions, dtypes, supported operators, and available telemetry. Run a small correctness check. Record unavailable paths as unsupported rather than assigning zero throughput.

### Layer 1: resource microbenchmarks

Measure matrix multiplication by shape and dtype, memory copy/streaming and random gather, host-device transfers, kernel launch overhead, storage sequential/random access, and collective communication. These supply measured ceilings and help diagnose later results. They do not rank ML usefulness on their own.

### Layer 2: operator and phase benchmarks

Measure attention, decode steps, embedding lookup, graph aggregation, histogram building, data decoding, optimizer steps, and checkpoint serialization. Keep realistic shapes and record bytes plus arithmetic where calculable.

### Layer 3: fixed model workloads

Hold model, dataset, quality conditions, and workload shape constant across devices or software variants. Publish kernel-only and complete-workload results separately. This supports reproducible comparisons without pretending to isolate silicon from all software effects.

### Layer 4: quality-constrained optimization

Allow quantization, sampling changes, pruning, optimizers, and architectures under an explicit quality budget. Compare Pareto fronts: latency/energy/cost versus quality. Include transformation and tuning costs when they matter to the intended deployment lifetime.

### Layer 5: operational scenarios

Add sustained operation, mixed arrivals, multiple models, real input pipelines, cold starts, thermal limits, cloud provisioning, checkpoint recovery, and multi-node scaling. Measure completed useful tasks and tail latency.

Avoid collapsing these layers into one opaque score. Publish separate capacity envelopes, latency-throughput curves, quality-efficiency fronts, and scaling curves. If an aggregate is desired, disclose weights and normalization and show which workloads were unsupported or failed.

## 11. Experimental design and statistical discipline

### 11.1 Three comparison tracks

**Controlled implementation:** same model, precision, shapes, and comparable code path; useful for mechanism isolation, though some devices may be disadvantaged by that implementation.

**Best supported deployment:** each device uses a tuned supported backend under the same quality and workload constraints; useful for purchasing/deployment decisions, but measures hardware plus software.

**Algorithmic efficiency:** different methods under fixed hardware and tuning/quality budgets; useful for comparing optimization strategies.

Never present a result from one track as if it answered all three questions.

### 11.2 Establish a baseline and isolate a cause

Start with a version-pinned, correct, stable baseline. Change one factor for initial diagnosis, then use small factorial designs for interactions such as batch × precision, sequence length × attention implementation, or workers × storage format. Randomize or counterbalance run order to reduce thermal and cache bias.

A bottleneck claim should combine a symptom, a mechanism, and a successful intervention. For example: decode latency scales with weight bytes; memory counters show high bandwidth; reducing weight traffic improves latency while compute stays underutilized. If only the latency correlation is available, label the diagnosis provisional.

### 11.3 Timing boundaries

Record download/provisioning, process initialization, model load, compilation/autotuning, warmup, measured execution, validation, and shutdown separately. Synchronize asynchronous accelerators at the measurement boundary or use appropriate device events. Do not accidentally measure only command enqueueing. Ensure lazy frameworks actually evaluate the outputs.

For throughput loops, avoid adding per-step synchronization that changes the workload. For latency measurements, explicitly define whether synchronization and transfer are included. Use profiler runs for diagnosis and separate minimally instrumented runs for headline performance.

### 11.4 Repetition and uncertainty

Pilot to estimate variability. As a starting proposal, use at least five independent process repetitions for short systems benchmarks and at least three seeds for learning-sensitive comparisons; increase them when intervals overlap or variance is high. These are starting rules, not guarantees of statistical power.

Preserve raw observations. Report median and uncertainty, plus p95/p99 only with enough requests to estimate tails responsibly. Bootstrap at the run level when repeated steps are correlated; thousands of steps inside one run are not thousands of independent machines. Training seeds and timing repetitions answer different uncertainty questions.

### 11.5 Load generation

Closed-loop concurrency is appropriate for a fixed number of active users but can hide overload because requests slow down together. Add open-loop arrival-rate tests with declared Poisson or trace-based arrivals, bursts, and finite duration. Count every timeout, rejected request, and failed output. Report offered load, achieved throughput, backlog, and goodput.

Keep prompt/output length distributions, shared-prefix rate, and language mix fixed when comparing serving systems. Test both fixed-length diagnostic requests and realistic early-stopping generation; the latter changes actual work.

### 11.6 Capacity boundaries and failed runs

Increase batch, context, model size, or dataset size until the declared limit is reached. Record OOM, host-memory exhaustion, unsupported operator, compiler failure, numerical divergence, timeout, and quality failure separately. Search near a boundary in a fresh process to avoid allocator/history artifacts.

Publish maximum feasible workloads with their quality and latency. A model that loads but cannot complete the target context is not a successful capacity result. A slow offloaded configuration may still be valuable as a feasibility result.

### 11.7 Energy measurement

Sample fast enough for the workload duration and document sensor resolution. Align energy integration to timing boundaries. For short jobs, repeat enough work to exceed sensor granularity, without silently changing batching or cache behavior. On laptops, distinguish adapter power, battery discharge, and charging behavior. On shared cloud hardware, state when only accelerator telemetry is available.

Do not compare a GPU rail on one machine against a full wall meter on another as equivalent energy. The 2026 energy study explicitly reports different package and accelerator boundaries on integrated systems, making this distinction material. [Energy-study instrumentation](https://arxiv.org/html/2610.14389v1).

## 12. A practical first benchmark portfolio

The companion [experiment catalogue](experiment-catalogue.md) gives detailed cases. A useful initial implementation sequence is:

1. Environment capture, timing correctness, memory accounting, and raw result storage.
2. CPU linear/tree workloads and a dense CNN with real versus resident input paths.
3. Local dense LLM prefill/decode plus context, batch, precision, and offload sweeps.
4. Diffusion image generation and vector retrieval, both with quality gates.
5. Sustained laptop/desktop testing and energy measurement.
6. MoE, graph, recommendation, 3D, and distributed cases on suitable hardware.
7. RAG, agent workflows, post-training, and emerging architecture comparisons.

Use identical small workloads for common-denominator comparisons and additional capacity tiers to reveal what larger machines enable. Do not shrink every workload to the smallest device: that would erase capacity as a meaningful advantage. Conversely, do not rank a laptop solely on a server-scale workload it was never expected to fit.

Suggested reporting panels are: feasibility matrix; prefill/decode throughput versus context; latency versus offered load; quality versus joules/task; performance versus elapsed sustained runtime; and strong-scaling efficiency with communication breakdown. No measured plots are supplied here because this task performed research rather than benchmark execution.

## 13. Research gaps and explicit limits

The strongest public evidence is unevenly distributed. Transformer serving and NVIDIA accelerator kernels have abundant papers; cross-vendor consumer devices, laptop thermal behavior, and identical-model NPU comparisons are less standardized. Published speedups often bundle algorithm, kernel, scheduler, and hardware changes.

Further work should prioritize:

- Comparable wall-energy measurements across integrated and discrete systems.
- Windows Arm, native Linux Arm, x86, and macOS paths for the same useful tasks.
- Sustained performance on actual laptop chassis, not only accelerator names.
- Low-concurrency local inference versus saturated server serving.
- Performance near memory-capacity boundaries, including offload and allocation failures.
- Quantization calibration sensitivity, long-context quality, multilingual prompts, and structured outputs.
- Distribution shift in cache hit rates, expert routing, graph degree, and recommendation hot sets.
- Full cost of compilation, tuning, data preparation, and failure recovery.
- Reproducible quality-speed comparisons for diffusion language and hybrid/state-space models.
- Scientific workloads where precision and physical accuracy prevent low-bit shortcuts.

This review does not establish a current fastest computer, reproduce paper results, provide a full procurement price survey, or certify any local implementation as MLPerf-compliant. Its contribution is a broad, evidence-linked taxonomy and a concrete experimental design foundation.

## 14. Core reading route

For mechanisms, start with [Roofline](https://escholarship.org/uc/item/5tz795vq), [FlashAttention](https://arxiv.org/abs/2205.14135), [ZeRO](https://arxiv.org/abs/1910.02054), [PagedAttention](https://arxiv.org/abs/2309.06180), and [DLRM](https://arxiv.org/abs/1906.00091).

For controlled evaluation, use [MLPerf Training](https://mlcommons.org/benchmarks/training/), [MLPerf Inference](https://mlcommons.org/benchmarks/inference-datacenter/), [AlgoPerf](https://mlcommons.org/benchmarks/algorithms/), and [OGB's reporting rules](https://ogb.stanford.edu/docs/leader_overview/).

For present research questions, read [2026 AlgoPerf results](https://arxiv.org/abs/2610.13036), [2026 energy measurement](https://arxiv.org/abs/2610.14389), [2026 mobile NPU diagnosis](https://arxiv.org/abs/2607.05475), [DiffusionGemma](https://arxiv.org/abs/2608.00146), and [CAP MoE placement](https://arxiv.org/abs/2607.05116), retaining their setup-specific limitations.

For implementation, consult [PyTorch tuning](https://docs.pytorch.org/tutorials/recipes/recipes/tuning_guide), [CUDA best practices](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/), [XGBoost GPU memory guidance](https://xgboost.readthedocs.io/en/stable/gpu/), and the backend-specific documentation linked above.
