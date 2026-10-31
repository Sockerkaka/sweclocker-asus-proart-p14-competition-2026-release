# Benchmark coverage with a practical core suite

## 1 Recommended starting point

The recommended minimum candidate for this catalogue is **five workload families plus one shared diagnostic module**:

| Module | Role | Distinct contribution |
|---|---|---|
| BC-00 | Small execution probes | Dispatch, arithmetic intensity, layout, transfer, compilation and placement controls |
| BC-01 | Dense causal transformer | Prefill versus decode, growing state, dense projections, attention and training state |
| BC-02 | Convolutional vision | Spatial reuse, convolution/workspace choices, input processing and activation-heavy training |
| BC-03 | Embedding interaction | Large categorical tables, random access, hot-set locality and segmented reduction |
| BC-04 | Graph learning | Topology-dependent sampling, irregular aggregation, degree imbalance and feature movement |
| BC-05 | Histogram trees | Data-dependent split construction, histogram storage and branching during inference |

This is a proposal for a broad systems-diagnostic core, not a claim that five families exhaust machine learning. It includes classical ML because a catalogue restricted to dense neural networks would systematically under-test CPU execution, branching and histogram construction. It retains both embeddings and graph learning because their similar-looking memory traffic has different causes and control structure.

The full core contains **17 case groups**, not six individual timed runs. Each group includes specified contrasts and a bounded shape or size sweep. Two groups measure forward/backward/update execution; they do not establish time to learning quality. Cold/warm behavior, placement verification, correctness and sustained operation are shared protocols. Counting those costs explicitly prevents “small suite” from becoming a misleading label.

A smoke run can execute one representative case from each module. It proves basic operation, not coverage. The full diagnostic core should precede any broad platform conclusion. Specialist and distributed extensions make additional claims possible without imposing their cost on every laptop or workstation test.

## 2 What the research supports

### Representative subsets need an explicit purpose

Fathom assembled eight archetypal deep-learning workloads and examined their performance profiles, inference/training behavior and scaling. Its enduring lesson is to select diverse computational structures rather than many closely related model names. The particular historical model list is not a sufficient contemporary suite. [S01](https://arxiv.org/abs/1608.06581)

AIBench Training makes a particularly relevant distinction between a subset for repeatable performance ranking and one for workload characterization. It reports a 64% reduction in benchmarking cost for its ranking subset relative to its full suite, in its historical evaluation. That result demonstrates the value of deliberate reduction; it does not predict the savings of this proposed suite or establish coverage of modern LLM serving. [S02](https://arxiv.org/html/2004.14690v4)

FAMBench separately identifies models, implementations, modes and configurations, with ordinary, optimized and microbenchmark implementations. That structure is useful here: changing a mode or configuration can reveal more than adding another model with the same dominant execution path. [S03](https://github.com/facebookresearch/FAMBench)

DeepBench provides operation-level tests, useful for identifying implementation behavior without complete training or application pipelines. Such probes cannot establish learning quality, service latency or pipeline bottlenecks by themselves. [S04](https://github.com/baidu-research/DeepBench)

### Scenario diversity can matter as much as model diversity

MLPerf Inference treats deployment scenarios and quality requirements as part of the benchmark. A latency-constrained service and unconstrained offline processing can exercise the same model differently. This supports retaining several execution regimes for one representative model rather than replacing them with a long model list measured only at batch one. [S05](https://arxiv.org/abs/1911.02549)

Current coverage is also evolving. MLPerf Inference v6.1 introduced end-to-end RAG and edge agentic inference, reflecting multi-stage and multi-turn execution. These provide a reason for optional pipeline and serving extensions; they do not imply that every introductory hardware suite must reproduce every production benchmark. Pin the benchmark version: older explanatory pages can describe workloads that differ from the current reference list. [S06](https://mlcommons.org/2026/09/mlperf-inference-v6-1-results/) [S07](https://github.com/mlcommons/inference)

### Quality cannot be removed to save time

DAWNBench motivates measuring time to a target accuracy rather than relying on minibatch speed alone. AlgoPerf similarly evaluates training algorithms against target performance and distinguishes tuning rules. A faster training step can accompany slower or unsuccessful learning, so the diagnostic core's step measurements must remain separate from a learning-efficiency claim. [S08](https://dawn.cs.stanford.edu/publications/dawnbench/dawnbench-end-end-deep-learning-benchmark-and-competition) [S09](https://mlcommons.org/benchmarks/algorithms/)

These sources support the methodology, not the exact number of proposed core modules. The core is an engineering synthesis that must survive deletion tests and held-out validation before being described as an empirically reduced suite.

## 3 Define coverage as the ability to expose a mechanism

A workload covers a pain point only when the configured test can make that mechanism observable and distinguish it from plausible alternatives. Merely containing a matrix multiplication, gather or convolution does not count. A large GEMM may never expose dispatch overhead; a tiny embedding table may never leave cache; a graph with uniform degree may hide imbalance.

Use five evidence states:

1. **Candidate:** the workload plausibly exercises the mechanism.
2. **Exercised:** the relevant operation or resource use is observed.
3. **Exposed:** the mechanism materially affects the measured outcome under the tested regime.
4. **Intervention supported:** a controlled change supports the causal explanation.
5. **Not established:** the feasible region, instrumentation or support is insufficient.

Only the latter two positive states justify strong diagnostic coverage claims. The mapping in this package is candidate coverage. It is not a measured heatmap.

Require two kinds of evidence for important pain points: an application-level effect and a discriminating contrast or probe. For example, a decode slowdown with context is suggestive; accompanying attention/KV timing and a controlled state-size intervention make the explanation stronger. A graph's poor throughput plus degree-balanced comparison distinguishes imbalance more effectively than a raw bandwidth number.

“Substantially different” therefore means different resource dependencies, execution structure, failure boundary, quality constraint or response to intervention. Different application labels alone are insufficient. Conversely, two workloads with correlated total runtimes can still reveal different failures and should not automatically be merged.

## 4 Why each core family earns its place

### Dense language models

One causal transformer supplies several distinct regimes: many-token prefill, one-token incremental decoding, long-context state growth and dense backward/update execution. These are separate case groups. Averaging them into tokens per second would hide the main differences the suite is meant to reveal.

A compact reference such as Qwen2.5-0.5B-Instruct makes initial execution practical and has a documented grouped-query attention architecture and context limit. It is a portability anchor, not a proxy for the bandwidth or capacity demands of a much larger model. Larger checkpoints belong to explicit scale strata, with shared-checkpoint comparisons within each stratum. [S10](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)

The core does not cover conditional expert routing, speculative acceptance, diffusion text or all alternative sequence architectures. Those require dedicated extensions because their critical mechanisms are absent from an ordinary dense autoregressive decoder.

### Convolutional vision

Convolution introduces spatial reuse, kernel/layout choices and workspace behavior not established by dense transformer tests. A training lane additionally exposes saved activations and optimizer work. The same input images can be presented as resident tensors or losslessly encoded files to isolate loading and decoding without changing their logical pixels.

Use a small natural dataset for reproducible correctness/quality anchors, and synthetic shape sweeps for execution stress. CIFAR-10 provides a compact, defined image task; its 32×32 images cannot establish realistic high-resolution detection, segmentation or image decoding performance. Upscaling them creates a diagnostic tensor geometry, not a new high-resolution dataset. [S11](https://www.cs.toronto.edu/~kriz/cifar.html)

A CIFAR-adapted ResNet-18 is a proposed release artifact, with stem and classifier modifications explicitly recorded. It must not be mislabeled as the stock ImageNet-pretrained model supplied by Torchvision. A stock ImageNet route is a separate, optional anchor. [S12](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.resnet18.html)

### Embedding interaction

DLRM motivates combining categorical embeddings with dense computation and illustrates why large tables need distinct treatment. A small controlled embedding-interaction graph exposes table size, lookup locality and segmented reduction without requiring a huge production dataset. [S13](https://arxiv.org/abs/1906.00091)

Keep table bytes, lookup count and bag-length distribution explicit. Changing the hot set at fixed table size is different from changing cardinality. A synthetic lookup benchmark establishes numerical correctness and systems behavior, not click-prediction quality. A real recommendation-quality extension can use an appropriately pinned Criteo dataset and trained checkpoint. [S14](https://ailab.criteo.com/ressources/)

### Graph learning

GNNMark examines training across graph structures and models, emphasizing their diverse compute and memory behavior. This motivates keeping graph learning separate from flat table lookup. A graph pipeline can be limited by neighborhood sampling, degree imbalance, integer indexing or repeated feature movement even when dense kernels are fast. [S15](https://people.bu.edu/joshi/files/gnnmark-ispass-2021.pdf)

Use a small GraphSAGE-style message-passing model with ogbn-arxiv as a natural anchor, retaining its official split and documented graph semantics. Add controlled synthetic graphs to vary degree distribution at matched node and edge counts. Their correctness can be checked against a reference aggregation; their altered topology does not preserve the original classification task. [S16](https://ogb.stanford.edu/docs/nodeprop/)

### Histogram trees

Trees add split-building, histograms, categorical/missing-value handling and data-dependent traversal. XGBoost documents GPU dataset storage and histogram working-memory behavior, including dependence on row structure, features, bins and nodes. Those mechanisms are not reliably represented by neural dense arithmetic. [S17](https://xgboost.readthedocs.io/en/stable/gpu/index.html)

Adult is a small mixed-type anchor for preprocessing and classification checks. It is too small to establish high-bandwidth or large-histogram behavior by itself, so add controlled larger synthetic tables. Repeating the same rows merely to fill memory changes neither diversity nor effective learning difficulty in the intended way. [S18](https://archive.ics.uci.edu/dataset/2/adult)

CPU-only execution on an accelerator-focused computer is a legitimate system result. It is not evidence of native NPU or GPU tree support. Preserve both the route's support status and the complete computer's outcome.

## 5 The shared probe pack has a narrow purpose

The probe pack covers four groups: launch/materialization; dense arithmetic with reuse and alignment variation; transfer/residency; and compilation/placement. It uses operations drawn from the application modules where possible. Its purpose is to explain results and catch harness errors, not to create an independent artificial overall score.

Do not optimize the probes so aggressively that they no longer resemble application paths. Record isolated and graph-embedded behavior separately. A kernel can look efficient in isolation while the model pays layout conversions, host gaps or repeated synchronization.

The cross-platform study's controls remain essential: actual completion timing, strict versus intentional hybrid placement, numerical policy, version pins and device-resident versus application boundaries. Unknown placement does not become verified because a benchmark completed successfully.

## 6 Avoiding false economy

A suite can become misleading through three shortcuts. First, shrinking every workload until it fits in cache removes the very memory and capacity behavior under investigation. Second, measuring only warm resident execution removes compilation, input movement and startup. Third, measuring only forward passes hides training state and update costs.

Use a common fixed-size baseline plus adaptive stress sweeps. Fixed-size points support cross-platform comparisons. Capacity-relative points find a local transition, but they do not represent equal work across systems. Label them accordingly and publish the actual size and memory use.

A module's cost includes setup, conversion, quality checks, compilation, measurements, repetitions, profiling and storage. A one-minute execution with hours of fragile setup may be a poor choice for a practical core. Conversely, reusing one model for prefill, decode and state tests can substantially reduce artifact and engineering costs while preserving distinct behaviors.

The core should also reuse data thoughtfully. One natural dataset can support a task-quality anchor and several semantics-preserving execution contrasts. Synthetic data should supply controlled property variation. Neither should impersonate the other.

## 7 How to decide whether two workloads are redundant

Start with execution signatures rather than only total runtime. Include operator-family shares, host/device gaps, memory traffic, working-set scale, input and transfer time, branch/index work, compilation behavior, placement and sensitivity to batch/shape/locality changes. Use normalized features and retain absolute capacities separately.

Then ask whether one workload predicts the other's important responses across platforms and interventions. High runtime correlation on two GPUs is weak evidence: both may simply scale with overall device speed. Normalize within platform or examine performance ratios under interventions, and validate on held-out hardware/backend combinations.

Deletion must preserve four things: required mechanisms, meaningful failure detection, practical platform conclusions and quality constraints. Remove a candidate only when a cheaper surviving case covers its role within predeclared error tolerances. Do not remove graph learning merely because embedding lookup is also memory-intensive; require evidence that its sampling and imbalance failures add no decision-relevant information in the intended scope.

Keep omitted workloads as periodic holdouts. A compact suite that never checks what it excludes cannot detect its own blind spots. The [selection protocol](selection-method.md) formalizes this process and includes a cost-aware coverage formulation.

## 8 Specialist and distributed extensions

Specialist additions should be triggered by a missing mechanism or deployment requirement. Image diffusion introduces iterative denoising plus fixed pipeline stages; MoE introduces routing and expert imbalance; retrieval introduces index construction and a recall/latency tradeoff; factorization introduces conditioning and solver choices. Audio, volumetric vision, simulation and state-space models introduce further cases that a compact core should not pretend to represent.

Latent diffusion research supports the distinction between repeated denoising and encoder/decoder stages. MegaBlocks highlights the interaction between MoE routing, padding and token dropping. These are reasons to preserve separate extension protocols rather than simply relabel a dense transformer test. [S19](https://arxiv.org/abs/2112.10752) [S20](https://arxiv.org/abs/2211.15841)

Distributed extensions need both communication probes and real computation. Collective tests expose message-size and topology effects; they do not establish training scaling under overlap, imbalanced work or changing global batch. NCCL Tests is one documented implementation route, not a vendor-neutral guarantee or a substitute for application measurements. [S21](https://github.com/NVIDIA/nccl-tests)

Storage is also a distinct extension. DLIO emulates configurable data-loading behavior, while MLPerf Storage provides a dedicated storage benchmark framework. These can expand the core's simple input-pipeline contrast into realistic file, shard, storage and checkpoint tests. [S22](https://github.com/argonne-lcf/dlio_benchmark) [S23](https://github.com/mlcommons/storage)

## 9 What to report

Publish a dashboard of mechanisms, cases, support and quality rather than a single “AI speed” number. For each case, report its exact model/data/configuration, timing boundary, numerical contract, support result, quality gate, cold/warm/sustained observations and uncertainty.

If an aggregate is useful, define its workload set and weights in advance. Do not pool tokens, images, graph nodes and training steps as if they shared a physical unit. Aggregate dimensionless ratios only within a declared comparable set, retain family-level results and show the excluded cells. Many transformer variants should not overwhelm one tree or graph case through accidental weighting.

A failure can be highly informative coverage: compilation rejection, unsupported backward operation, out of memory, quality failure or a service timeout. Record the reason rather than replacing it with zero throughput or silently choosing an easier model. Distinguish a budget-limited unmeasured case from a hardware failure.

The core's purpose is diagnostic coverage. A separate deployment profile can weight tasks by a user's real workload mix. Those are different objectives and can justify different minimal subsets.

## 10 The implementation decision

Build the six modules and 17 case groups as a versioned candidate suite. First qualify their correctness, provenance and instrumentation. Then pilot across meaningfully different platforms and both execution tracks. Use the observed cost and response matrix to test deletions and compare the reduced suite against omitted specialist workloads.

Until that pilot exists, the honest conclusion is: **five families plus probes are a well-motivated minimum candidate for broad single-system diagnosis; the smallest empirically adequate suite remains to be established.** The attached coverage map states exactly which mechanisms this candidate leaves to extensions or qualification.
