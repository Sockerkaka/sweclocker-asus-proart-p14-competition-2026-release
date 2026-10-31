# Evidence ledger: bottleneck transitions

Research cutoff: 23 October 2026. This ledger records primary sources used in the focused report, their evidentiary role, and limits on interpretation. It is a targeted scoping review, not a systematic search with exhaustive inclusion/exclusion counts. Search and inspection emphasized mechanisms, experiments, and counterexamples to simplistic compute-versus-memory classifications.

**Evidence status:** Peer review does not guarantee portability. Preprints are provisional. Documentation describes implementation behavior and may change. “Abstract inspected” means no detailed reproduction claim is made from that source. “Selected sections inspected” is not a claim to have audited the entire paper. No published experiment was replicated for this report.

Most quantitative statements below remain author-reported. Analytical examples in this package are separate, hypothetical calculations. Sources support mechanisms within their tested configurations; the proposed atlas extends those mechanisms into experiments rather than asserting their outcomes.

## Foundational models and measurement

### S01 — Roofline

[Original paper / Berkeley repository](https://escholarship.org/uc/item/5tz795vq). Established performance model; conceptual framework inspected in the broader review. Relates arithmetic intensity to compute and bandwidth ceilings. Supports the report's starting model, but a single DRAM roof does not capture launch overhead, dependency latency, cache tiers, communication, or capacity. Reproduction should measure attainable ceilings for the relevant precision and access pattern.

### S02 — NVIDIA matrix multiplication performance guide

[Official guide](https://docs.nvidia.com/deeplearning/performance/dl-performance-matrix-multiplication/index.html). Documentation; arithmetic intensity and tile/wave sections inspected. One historical example fixes a 256×128 tile on A100-SXM4-80GB with CUDA 11.2/cuBLAS 11.4: changing N from 1536 to 1544 at M=2304, K=4096 changes 108 tiles to 117 and adds a mostly empty wave. This supports nonmonotonic shape efficiency, not a current universal library threshold. Record kernel and version when reproducing.

### S03 — Nsight Compute profiling guide

[Official profiling guide](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html). Documentation; profiling and interpretation guidance inspected. Supports counter-based investigation and caution about replay, metric definitions, and collection overhead. Counters should corroborate a hypothesis rather than replace critical-path timing. Cross-architecture metric names and meanings need validation.

### S04 — NVIDIA convolution performance guide

[Official convolution guide](https://docs.nvidia.com/deeplearning/performance/dl-performance-convolutional/index.html). Documentation; shape/performance discussion inspected. Supports mapping convolution dimensions to implementation efficiency and investigating alignment and algorithm changes. Library versions, workspace limits, layouts, and precision remain part of the result; old hardware examples are mechanism illustrations rather than modern rankings.

## Language-model execution and architecture

### S05 — Mind the Memory Gap

[March 2025 preprint, inspected HTML version](https://arxiv.org/html/2503.08311v1). Methods and selected result tables inspected. Studies OPT 1.3B/2.7B and Llama 2 7B/13B with a dated vLLM configuration, synthetic offline requests and ShareGPT-derived online requests. Finds large-batch attention bandwidth and CPU gaps that challenge a universal compute-bound decode assumption. **Hardware ambiguity:** the text describes “H100 64GB HBM2” and a 1.63 TB/s ceiling; do not silently reinterpret this as a standard H100 SXM 80GB configuration. Reproduce the mechanism on explicitly identified hardware before transferring thresholds.

### S06 — LLM inference unveiled

[Survey and analytical treatment](https://arxiv.org/html/2402.16363v4). Selected analytical sections inspected. Provides context for phase-specific inference costs and hardware interactions. Used as synthesis support, not an independent replication of every underlying experiment. Follow original papers for quantitative claims.

### S07 — FlashAttention

[Original paper](https://arxiv.org/abs/2205.14135). NeurIPS 2022 work; mechanism reviewed. Supports reducing attention's high-bandwidth-memory traffic through tiling and recomputation. It does not make dense full attention linear in sequence length in arithmetic complexity. Test the implementation actually selected for the target shape and mask.

### S08 — FlashAttention-2

[Paper](https://arxiv.org/abs/2307.08691). ICLR 2024 work; mechanism reviewed. Work partitioning and reduced non-matmul overhead show that kernels with similar mathematical operations can differ in occupancy and scheduling efficiency. Useful for BT-05/08; reported speedups require matching implementation and hardware conditions.

### S09 — Speculative decoding

[Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192). ICML 2023 work; method reviewed in the broader compendium. Supports examining accepted useful tokens per verification cycle. Break-even depends on draft cost, target verification efficiency, acceptance, and concurrency. Equivalent sampling claims apply to the specified algorithm, not every heuristic speculative implementation.

### S10 — Mamba

[Original paper](https://arxiv.org/abs/2312.00752). COLM 2024 work; architecture/mechanism reviewed. A recurrent state-space alternative changes inference-state growth and kernel structure. Used to motivate architecture-specific transition maps. It does not imply all hybrid models avoid attention-state growth or outperform attention models at matched task quality.

### S11 — Latent attention and MoE inference bottlenecks

[Rethinking LLM Inference Bottlenecks: Insights from Latent Attention and Mixture-of-Experts](https://arxiv.org/abs/2507.15465). Latest inspected record revised January 2026; preprint. Earlier versions used a different title. Abstract and selected characterization context inspected. Motivates treating latent-state attention and MoE as changes to intensity and communication balance. Do not transfer dense GQA KV-byte formulas unchanged to MLA.

### S12 — DiffusionGemma

[2026 technical report](https://arxiv.org/html/2608.00146v1). Selected performance section inspected. Its single-H100 FP8 comparison uses 4096 input and 1024 output tokens from PG-19; an autoregressive comparator overtakes throughput at roughly concurrency 32 in that setup. The authors note high-batch tuning limits, and a quoted peak generation rate excludes prefill. Useful counterexample to concurrency-independent rankings; not a general diffusion-text crossover.

## Mixture-of-experts and offloading

### S13 — JANUS

[Inspected revised preprint](https://arxiv.org/html/2512.13525v4). Initially December 2025, revised August 2026. Architecture and methods inspected. Tests attention/expert resource management on systems up to four nodes, each with eight H100 80GB GPUs and substantial host/network resources. Supports activated-expert distribution and resource-pool balance as transition variables. Avoid extrapolating its cluster behavior to a single consumer GPU; use the revised paper's treatment of skew.

### S14 — MoE-CAP

[Canonical arXiv record](https://arxiv.org/abs/2412.07067), [NeurIPS 2025 proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/file/74bd547997917a20331d6df5e6049d6a-Paper-Datasets_and_Benchmarks_Track.pdf). Benchmark/characterization work; record and selected framework material inspected. Supports evaluating MoE with architecture-aware performance constraints. A separate arXiv record, 2505.11415, is withdrawn as a duplicate and is not counted as independent evidence. Reproduction should retain routing and per-expert batch statistics.

### S15 — KTransformers

[SOSP 2025 paper](https://madsys.cs.tsinghua.edu.cn/publication/ktransformers-unleashing-the-full-potential-of-cpu/gpu-hybrid-inference-for-moe-models/SOSP25-chen.pdf). Methods and hardware excerpts inspected. Includes large dual-socket DDR5 hosts and discrete GPUs; reported local and cross-socket bandwidth differ substantially. Supports hybrid placement as a capacity/traffic tradeoff and NUMA as a confounder. Its host scale and tuning are essential conditions, not optional implementation details.

### S16 — FlexGen

[ICML 2023 paper](https://proceedings.mlr.press/v202/sheng23a/sheng23a.pdf). Selected system design and evaluation sections inspected. Optimizes throughput using GPU, CPU, and disk tiers and compression. Supports residency transitions and the possibility of superlinear improvements when a slower tier is avoided. Its large-batch throughput objective must not be equated with low interactive latency; include complete request time when reproducing.

### S17 — ZeRO-Infinity

[SC 2021 paper](https://arxiv.org/abs/2104.07857). System mechanism reviewed. Supports memory-hierarchy offload and overlap as ways to expand training feasibility. It does not remove transfer costs; achievable overlap depends on compute, buffers, links, and scheduling. Separate feasibility gains from faster step time.

## Training, scaling, and learning efficiency

### S18 — Megatron-LM parallelism at scale

[Efficient Large-Scale Language Model Training on GPU Clusters](https://arxiv.org/abs/2104.04473). SC 2021; abstract and scheduling context inspected. Demonstrates combining tensor, pipeline, and data parallelism, including interleaved scheduling. Supports topology/schedule-dependent boundaries. Reported large-cluster efficiency is not a prediction for small PCIe-only systems.

### S19 — GPipe

[Paper](https://arxiv.org/abs/1811.06965). NeurIPS 2019; scheduling mechanism reviewed. Supports microbatching as a means to reduce pipeline bubbles. The report's idealized efficiency expression omits imbalance, communication, and small-kernel penalties; those must be measured before selecting a schedule.

### S20 — Critical batch size and data scale

[ICLR 2025 paper record](https://arxiv.org/abs/2410.21676). Abstract and conference context inspected. Studies language models from 85M to 1.2B parameters on C4 and relates critical batch behavior strongly to data scale in its experiments. Supports separating statistical efficiency from device saturation. Does not establish a universal critical batch for other optimizers, tasks, or training durations.

### S21 — Best optimizer depends on batch size

[October 2026 preprint](https://arxiv.org/abs/2610.08975). Abstract inspected; very recent evidence. Reports batch-conditioned optimizer comparisons after tuning. Supports treating optimizer choice and tuning as confounders in time-to-quality comparisons. This report does not independently validate the optimization results or assign a universal optimizer ranking.

### S22 — Data stalls in DNN training

[VLDB paper](https://www.vldb.org/pvldb/vol14/p771-mohan.pdf), [arXiv record](https://arxiv.org/abs/2007.06775). Published in the 2021 VLDB volume; inspected experimental decomposition and methods. Synthetic/resident, cached, and storage-dependent paths help distinguish ingestion costs. Substitutions may change real work, so use them diagnostically and retain an end-to-end reference. Web indexing dates are not publication dates.

## Serving, queueing, and temporal effects

### S23 — DistServe

[OSDI 2024 paper record](https://arxiv.org/abs/2401.09670). System mechanism reviewed. Separating prefill and decode addresses interference under service objectives. Supports measuring useful goodput and transfer/partitioning costs. Benefits depend on request distribution, topology, resource allocation, and SLOs.

### S24 — Sarathi-Serve

[OSDI 2024 paper record](https://arxiv.org/abs/2403.02310). System mechanism reviewed. Chunked prefills and scheduling address throughput/latency tradeoffs. Useful comparator to phase separation; chunking may also change kernel efficiency and overhead. Compare equal resources and service objectives.

### S25 — Queueing model of LLM serving

[September 2026 preprint](https://arxiv.org/abs/2609.20957). Abstract/model summary inspected. Uses an analytical approximation involving overhead, token compute, and KV access; validation includes H100 runs with Llama 3.1 8B and Qwen2.5 14B under light/moderate loads. Mean prediction accuracy in those regimes is not evidence of accurate overload or tail-latency prediction. Use as a hypothesis model with measured residuals.

### S26 — Client-side LLM benchmark bias

[May 2026 preprint](https://arxiv.org/abs/2605.24217). Abstract and methodological framing inspected. Identifies client implementation as a source of benchmark distortion. Supports logging actual offered load and validating generator capacity independently. No client should be assumed universally unbiased based solely on this paper.

### S27 — ETCInfer

[September 2026 preprint](https://arxiv.org/html/2609.15230v1). Selected methodology inspected. Combines trace-driven thermal/CFD modeling with experimental validation. Supports thermal state as a time-dependent system variable. Preserve the distinction between simulation-derived cluster outcomes and direct measurements; do not use it as empirical evidence for a particular laptop's throttling point.

## Irregular and classical ML

### S28 — SALIENT

[MLSys 2022 paper record](https://arxiv.org/abs/2110.08450). Abstract and system description inspected. GraphSAGE experiments, including papers100M, emphasize CPU sampling and pipelined data movement. Supports BT-26 and input-stage profiling. Results do not establish sampling dominance for full-graph training, every architecture, or different feature placement.

### S29 — GNN bottleneck characterization

[Neurocomputing 2021 publisher page](https://www.sciencedirect.com/science/article/pii/S0925231221003659). Publisher abstract inspected. Examines several GNN architectures, including GCN, GGNN, GAT, and GaAN, and discusses edge computation and sampling-related costs. Used as broad characterization evidence; detailed numeric thresholds are not reproduced from an abstract-only inspection.

### S30 — DLRM

[Original paper](https://arxiv.org/abs/1906.00091). Architecture description reviewed. Establishes a concrete sparse-embedding/dense-network workload family. Supports separating embedding access and dense computation; the report's cache/skew/concurrency experiments are proposed analyses, not claims that the original paper tested every boundary.

### S31 — HSTU characterization

[IEEE Computer Architecture Letters 2025 record](https://ieeexplore.ieee.org/abstract/document/10908052/). Abstract inspected. Highlights attention-related costs in a newer recommendation architecture. Used to prevent treating all recommendation models as embedding-table workloads. No detailed speedup or hardware threshold is inferred from inaccessible full experimental tables.

### S32 — Beyond the memory wall in GPU data processing

[August 2026 preprint](https://arxiv.org/abs/2608.13696). Abstract inspected. GPU dataframe/database workloads motivate instruction-throughput limits beyond a bandwidth-only explanation. This is adjacent evidence for ML preprocessing, not direct neural-network benchmark evidence. Include an instruction/dependency hypothesis and test it rather than transferring reported database speedups.

### S33 — XGBoost

[KDD 2016 paper](https://arxiv.org/abs/1603.02754). System design reviewed. Cache access, sparsity-aware execution, and out-of-core processing establish relevant transition mechanisms. Modern GPU and external-memory implementations need their own version-specific evidence; the original paper alone cannot characterize them.

### S34 — XGBoost GPU and external memory

[GPU documentation](https://xgboost.readthedocs.io/en/stable/gpu/), [external-memory documentation](https://xgboost.readthedocs.io/en/stable/tutorials/external_memory.html). Current documentation inspected. Describes memory representations, histogram/workspace concerns, and host/storage execution paths. “Stable” links are mutable; record the installed version and resolved documentation version when running experiments. Unsupported algorithm combinations should be treated as capability boundaries.

### S35 — GPyTorch / BBMM

[NeurIPS 2018 paper record](https://arxiv.org/abs/1809.11165). Abstract and algorithmic framing inspected. Uses iterative matrix-matrix formulations for GP inference. Supports examining iteration count, conditioning, preconditioning, and tolerance alongside matrix size. It is not a blanket O(n²) guarantee for all kernels and required accuracies.

### S36 — LightGP

[May 2026 preprint](https://arxiv.org/abs/2605.17898). Abstract inspected. Reports implementation gains for exact GP cases on an Apple M4 CPU and RTX 3060 GPU; the CUDA comparison's gap narrows at larger matrices. Supports investigating small-problem overhead, but detailed crossover claims require full methods review and reproduction before catalogue promotion.

## Hardware and runtime documentation

### S37 — DGX Spark specifications

[Official product page](https://www.nvidia.com/en-us/products/workstations/dgx-spark/). Current specifications inspected. Lists 128 GB unified LPDDR memory and 273 GB/s bandwidth. These are product specifications, not measurements of a model's achievable bandwidth or throughput. Advertised sparse FP4 compute is not interchangeable with dense BF16 throughput.

### S38 — RTX Spark specifications

[Official specifications](https://www.nvidia.com/en-gb/products/rtx-spark/specifications/). Current product-family information inspected. Includes laptop and desktop configurations with different power/capacity options. Keep separate from DGX Spark and record the exact shipping configuration. Specifications do not establish sustained thermal behavior or runtime compatibility for every model.

### S39 — Mobile NPU/CPU phase comparison

[2026 mobile LLM study, inspected revision](https://arxiv.org/html/2607.05475v2). Methods and phase conclusions inspected. Tests four Snapdragon smartphones across three generations, with 16 GB memory configurations. Phase-dependent placement findings motivate separate prefill/decode tests. They do not directly characterize laptop NPUs, other vendors, or later runtimes.

### S40 — PyTorch tuning guide

[Official guide](https://docs.pytorch.org/tutorials/recipes/recipes/tuning_guide). Current documentation reviewed. Supports investigation of fusion, compilation, CPU/NUMA configuration, and input pipelines. Individual recommendations are workload-dependent; benchmark cold and warm execution and record graph breaks and shape diversity.

## Evidence gaps and promotion rules

The strongest reusable findings concern mechanisms: reuse changes intensity; capacity alters residency; kernels and scheduling create discontinuities; overlap determines exposure. Exact boundary values are much less portable. Several 2026 papers are recent preprints, and some sources were inspected only at abstract level. Those entries motivate tests but should not be treated as fully audited benchmark records.

Before promoting a published numeric threshold into the catalogue, capture the full model/configuration, software commit, hardware topology, precision, input distribution, timing boundary, and quality criterion. Resolve source inconsistencies, then reproduce at least representative points on both sides. Store a failed replication or a shifted boundary as evidence rather than silently replacing the original claim.
