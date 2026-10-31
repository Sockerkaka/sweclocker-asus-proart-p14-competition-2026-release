# Specialist and distributed extensions

## When an extension becomes necessary

An extension is optional for the broad diagnostic core, but mandatory for claims about the mechanism it owns. A diffusion workstation comparison needs the diffusion pack. A multi-node training comparison needs distributed computation and communication tests. “Optional” describes suite composition, not permission to infer unmeasured behavior.

Reuse core artifacts and harness components where possible, while retaining the new stage, quality gate or topology that justifies the extension. The rows below are packs; they may contain multiple distinct protocols and should not be counted as single timed runs.

## Specialist catalogue

| ID | Pack | Trigger for inclusion | Minimum additional test | Main quality or correctness requirement | Sources |
|---|---|---|---|---|---|
| SX-01 | Speculative generation | Drafting or multi-token verification is a deployment option | Same target model with speculation off/on; prompt difficulty and acceptance sweep | Target-distribution guarantee where applicable, implementation checks and task evaluation | S28 |
| SX-02 | Alternative sequence execution | Parallel text generation, recurrent/state-space or hybrid models are relevant | Separate matched-task protocols for each architecture; context and generation-length curves | Task-level quality; do not assert same-model equivalence | S26 |
| SX-03 | Conditional experts and sparse recommendation updates | MoE routing or training large categorical tables matters | Balanced/skewed routing, expert batch sizes; separately test repeated-index sparse updates | Token-drop policy, output quality and update correctness | S13,S20 |
| SX-04 | Factorization and iterative solvers | Gaussian processes, kernel methods or scientific ML matter | Cholesky/triangular solve versus declared iterative route; size and conditioning sweep | Residual, predictive quality and solver tolerance | S29 |
| SX-05 | Image and video diffusion | Image/video generation is a target application | Complete encoder/denoiser/decoder pipeline; resolution, steps and batch contrasts | Quality at each step policy; stage-correctness checks | S19 |
| SX-06 | Dense prediction and volumetric vision | Detection, segmentation, 3D or large outputs matter | One target task with native geometry, output/postprocessing and shape sweep | Task metric such as AP or Dice with fixed evaluation policy | S07 |
| SX-07 | Audio and streaming perception | Speech or low-latency audio is part of the workload | Feature extraction plus encoder/decoder; duration and chunk-boundary contrasts | Word error or relevant task metric and deadline failures | S30 |
| SX-08 | Retrieval and multi-model pipelines | ANN search, RAG or reranking is deployed | Index build and query at fixed recall, then embedding/retrieval/reranking/generation pipeline | Retrieval recall plus end-task quality; index-build cost retained | S06,S24 |
| SX-09 | Simulation and reinforcement learning | Environment interaction or online learning dominates | Policy-only versus full rollout/update with same environment semantics | Return distribution or success rate; reset/termination correctness | S31 |
| SX-10 | Storage, compression and checkpoints | Real input/storage scale exceeds the core's small image contrast | File/shard/layout and entropy contrasts; loading plus checkpoint write/read | Identical decoded records or declared lossy quality; recoverable checkpoint | S22,S23 |

## Specialist protocol details

**SX-01:** Record proposed, accepted and emitted tokens, target verification work, draft latency, sampling policy and memory use. Compare at fixed target model and output task. Acceptance is data-dependent; a high-acceptance synthetic prompt alone can overstate benefit. The speculative-decoding paper supplies a distribution-preserving algorithm under its conditions, not a guarantee for every product using the same label. [Speculative decoding](https://arxiv.org/abs/2211.17192)

**SX-02:** Keep two separate branches: parallel text generation and recurrent/state-space execution. The Mamba source motivates the second; it does not establish performance or quality of diffusion text. Different architecture families should be compared at a task-quality target and explicit resource budget. Do not treat removal of a KV cache as proof that all state-management costs disappear. [Mamba](https://arxiv.org/abs/2312.00752)

**SX-03:** For MoE, record routing histograms, tokens per expert, padding, token dropping, expert residency and dispatch/combine costs. A balanced routing fixture is a control, not a substitute for natural routing. For embedding training, test repeated-index accumulation, optimizer state and sparse-versus-dense updates separately; these are not equivalent to MoE routing. This pack groups related optional implementation work without claiming they are one mechanism.

**SX-04:** Use well-conditioned and deliberately ill-conditioned positive-definite systems, with construction and regularization recorded. Measure kernel construction, factorization/iteration, prediction and memory separately. Solver tolerance and preconditioning can change both work and error. GPyTorch's matrix-based iterative inference provides a concrete alternative to treating every GP as a fixed cubic factorization. [GPyTorch paper](https://arxiv.org/abs/1809.11165)

**SX-05:** Count denoiser evaluations, fixed text/vision encoding, latent decoding and postprocessing. Reducing steps is a quality-affecting intervention. Video is a separate scale/temporal branch, not an extrapolation from still-image pixels. Reuse the sustained-power protocol because repeated denoising can reach a different operating regime from short inference.

**SX-06:** Choose the actual application geometry. Detection needs variable outputs and postprocessing; segmentation needs dense outputs; 3D tasks need volumetric activation and workspace accounting. A single chosen task covers its own route, not all three. Preserve native data semantics and label tiling, patching and overlap reconstruction.

**SX-07:** Fix audio preprocessing, sample rate, language/task, segmentation and decoder policy. Measure real-time factor and deadline misses as well as model latency. A short isolated feature tensor misses file decoding and streaming boundaries. Whisper is a candidate speech route; its existence does not imply that every streaming configuration is native or equally accurate. [Whisper project](https://github.com/openai/whisper)

**SX-08:** Include build time, index size, query batch, filter selectivity and recall. ANN-Benchmarks provides a useful recall/performance evaluation structure. For RAG, record stage-specific and end-to-end quality; excellent retrieval recall does not prove a correct generated answer. Keep external service/network latency separately attributable. [ANN-Benchmarks](https://github.com/erikbern/ann-benchmarks)

**SX-09:** Separate environment stepping, observation preparation, policy inference, replay or rollout collection and updates. Gymnasium distinguishes environment interaction and termination/truncation semantics; preserve those semantics when vectorizing. A faster simulation that changes trajectories or episode endings is not an execution-equivalent optimization. [Gymnasium](https://gymnasium.farama.org/introduction/basic_usage/)

**SX-10:** Use both compressible and incompressible synthetic records only when the codec/layout mechanism is the target; retain realistic natural records for an application anchor. Define cache state, storage tier, data ownership and checkpoint durability. A checkpoint write benchmark needs a successful restore check before its throughput is useful.

## Distributed and topology catalogue

| ID | Pack | Trigger for inclusion | Minimum additional test | Main interpretation limit | Sources |
|---|---|---|---|---|---|
| DX-01 | Collective and point-to-point probes | More than one device or node communicates | Message-size sweep for required collectives and links; synchronized correctness | Link/collective results do not establish application scaling | S21,S27 |
| DX-02 | Data-parallel training | Replicated training or sharded optimizer state | Strong/weak scaling lanes with update semantics and overlap recorded | Step efficiency is separate from time to learning quality | S08,S09,S27 |
| DX-03 | Expert and embedding distribution | Expert/table sharding or all-to-all exchange | Balanced and skewed work with real dispatch/return paths | Average traffic hides stragglers and routing imbalance | S13,S20,S27 |
| DX-04 | Tensor and pipeline parallelism | A model is partitioned across devices | Partition and microbatch sweep; bubbles, communication and memory | Larger effective batch or changed model cannot be hidden in speedup | S27 |
| DX-05 | Serving queues and stage separation | Concurrent service, continuous batching or prefill/decode separation | Offered-load and length-mixture sweep; colocated versus separated stages | Fixed-batch throughput does not imply latency-constrained capacity | S05,S06 |
| DX-06 | NUMA and memory tiers | Remote sockets, shared links or host/storage offload matter | Local/remote placement and residency-pressure contrasts | This pack can apply to one machine; it is not necessarily distributed computing | S17,S21,S27 |

Start DX-01 with the actual topology and collective library available on the platform. Record ranks, process placement, message bytes, arithmetic operation and correctness. Algorithmic bandwidth and bus-bandwidth estimates can have different definitions; do not merge them into a common unlabeled bandwidth metric. Application-level tests should use the same topology and route as the probes.

DX-02 needs two clearly separated scaling questions. Strong scaling holds total work and effective global batch fixed; weak scaling grows work with resources. If preserving batch requires accumulation changes, count their cost. For learning efficiency, extend through BQ-01. Successful communication does not prove consistent updates across ranks.

DX-03 should measure the slowest rank and completion skew as well as averages. Record routing and table ownership, transferred bytes, capacity constraints and communication overlap. A uniform all-to-all probe cannot replace a naturally skewed expert or embedding pipeline.

DX-04 records partition boundaries and microbatch count, including setup and stage imbalance. Use a fixed checkpoint and quality contract. If a larger model is the reason for sharding, report that as capacity enablement, alongside any common-fitting-model comparison.

DX-05 can begin on one device. Use a declared arrival process, request length distribution and service-level objective. Track queueing, prefill, decode, retries, preemption and useful completions. When stages are separated across devices or nodes, include state transfer and additional resource cost. An edge agentic task additionally needs multi-turn state and intrinsic task checks; deterministic replay is a narrower diagnostic lane.

DX-06 includes CPU NUMA, host/device transfers and memory-tier contention. Distinguish a residency change from a compute-backend change. Record effective page placement and actual traffic when observable. Unsupported offload is a capability outcome; silently shrinking the workload defeats the experiment.

## Learning-quality qualification

**BQ-01 is required whenever the conclusion concerns training efficiency, optimizer changes, larger effective batches or approximate updates.** It is separate from the 17 routine diagnostic groups because complete learning runs have different costs and statistical requirements.

Freeze the validation target, recipe-selection budget, dataset splits and evaluation schedule before final runs. Measure wall-clock time to the target over independent seeds, and retain non-converging runs as censored/failure outcomes according to a predeclared rule. Record examples/tokens and updates consumed, not only time. Use the earlier study's noninferiority gates for changes that may affect final quality.

Pilot with one affordable vision task and one sequence task, then expand where the deployment requires it. Do not claim a universal optimizer result from those two anchors. Use development data for recipe selection and keep final evaluation data untouched. A fixed number of fast steps can diagnose backward execution but cannot replace this qualification.

## Extension promotion and retirement

Promote a pack into a deployment-specific core when it repeatedly changes a decision, detects a distinct failure or represents a major share of actual use. Retire a particular configuration only after a cheaper retained test preserves its required behavior on held-out platforms. Keep the retired configuration as a periodic audit candidate; software changes can make old redundancy assumptions obsolete.
