# Core suite specification

## Scope and counting

The proposed core has six modules: one probe pack and five workload families. It has 17 required case groups, including two neural-training execution groups. A group is a protocol with controlled contrasts, not one scalar timing. Multiple artifacts can instantiate one family. “Five families” does not mean five checkpoints or five runs.

The cases below are proposed starting configurations. Freeze exact model revisions, dataset hashes, generator versions, compiler settings and numerical policies during implementation. No checkpoints have been trained or qualified as part of this research. The CIFAR and graph task anchors need a reproducibly trained reference artifact before publication; this is a release requirement, not work to charge independently to every tested device.

## Module catalogue

| ID | Module | Required case groups | Unique reason to retain it | Evidence sources |
|---|---|---|---|---|
| BC-00 | Execution probes | 4 | Controlled interventions for dispatch, reuse, transfer and compilation/placement | S03,S04 |
| BC-01 | Dense causal transformer | 4 | Distinguishes prefill, incremental decode, state pressure and dense training execution | S05,S10 |
| BC-02 | Convolutional vision | 3 | Spatial kernels, input preparation and convolutional activation/backward behavior | S11,S12 |
| BC-03 | Embedding interaction | 2 | Table footprint and access skew without topology or growing sequence state | S13,S14 |
| BC-04 | Graph learning | 2 | Sampling and topology-dependent aggregation, including degree imbalance | S15,S16 |
| BC-05 | Histogram trees | 2 | Split construction and histogram storage, then data-dependent traversal | S17,S18 |

## Required case groups

| ID | Module | Case | Controlled contrast | Primary output |
|---|---|---|---|---|
| CC-01 | BC-00 | Dispatch and materialization | Small operation chain versus supported fused/captured path; same outputs | Completed latency, host gaps, kernel count, setup cost |
| CC-02 | BC-00 | Dense reuse and layout | Projection row count, neighboring alignment and stride variants | Time, effective work rate, kernel choice and reorders |
| CC-03 | BC-00 | Residency and transfer | Same tensors device-resident versus application input/output boundary | Both elapsed times, transfer evidence and peak memory |
| CC-04 | BC-00 | Compilation and placement | Cold/warm and new shape; strict target versus declared hybrid | Compile events, actual placement, failures and first result |
| CC-05 | BC-01 | Prefill | Short versus long prompt and batch variation | Prefill latency, useful input tokens/s and temporary memory |
| CC-06 | BC-01 | Incremental decode | Fixed generated length at two initial context lengths | First-token and per-step latency, state size and phase profile |
| CC-07 | BC-01 | KV pressure | Batch/context sweep with same checkpoint and cache precision | Feasibility boundary, allocation/offload behavior and throughput |
| CC-08 | BC-01 | Dense training execution | Fixed small decoder, microbatch/length sweep, complete update | Forward/backward/update times, peak memory and gradient checks |
| CC-09 | BC-02 | Resident convolutional inference | Batch and spatial-shape sweep with fixed architecture | Latency, convolution path, workspace and output checks |
| CC-10 | BC-02 | Image input pipeline | Same logical pixels from tensors versus lossless encoded files | Loading/decode time, accelerator idle time and application latency |
| CC-11 | BC-02 | Convolutional training execution | Microbatch sweep with fixed update semantics | Step breakdown, activation memory and gradient/update checks |
| CC-12 | BC-03 | Uniform embedding access | Table cardinality sweep, then batching at fixed total lookup count | Lookup/reduction latency, table bytes and memory behavior |
| CC-13 | BC-03 | Skewed embedding access | Same table and lookup count, changed hot-set distribution | Locality sensitivity, cache evidence and tail latency |
| CC-14 | BC-04 | Natural graph pipeline | Sampling plus compute versus precomputed same neighborhoods | Sampling, feature movement, aggregation and task-anchor outputs |
| CC-15 | BC-04 | Degree imbalance | Synthetic balanced versus heavy-tailed graphs with matched nodes/edges | Aggregation latency, load imbalance and correctness |
| CC-16 | BC-05 | Histogram construction and fitting | Fixed algorithm; feature/bin/depth or sparsity contrast | Build/fit breakdown, histogram memory and validation metric |
| CC-17 | BC-05 | Tree prediction | Same fitted trees; small and bulk query batches | Traversal latency, throughput, branch behavior and output agreement |

## BC-00 Starting probe parameters

Use the same reference expressions on every supported route. Start with a repeated elementwise-plus-reduction chain on 256, 4,096 and 65,536 elements; validate the result and ensure lazy work has completed. Vary iteration count only to make measurement stable, and report the count. The fusion/capture contrast is a supported-backend intervention, not a guaranteed implementation on every platform.

For dense projections, use (M,K,N) with K=N=1,024 and M in {1, 16, 128, 512}. Add neighboring K/N values 1,023 and 1,025, and one transposed/strided representation. These are diagnostic proposals, not privileged hardware alignment assumptions. A larger 4,096-wide stratum is optional; its results remain separate. Validate all layout variants against the same mathematical result.

For movement, start with 1, 16 and 64 MiB payloads and a simple operation that consumes them. Measure resident and application boundaries separately; physical shared memory does not eliminate synchronization or traffic. For compilation, reuse these graphs with one new shape and preserve the actual cache policy. Use a route-specific unsupported-operation sentinel only after confirming its status in the tested version.

## BC-01 Starting language and training parameters

The initial natural inference anchor is Qwen2.5-0.5B-Instruct, with a pinned tokenizer and artifact. Use tokenized WikiText-2 raw validation passages for a fixed text schedule and held-out negative log-likelihood/perplexity checks. This is an execution and language-modeling anchor, not evidence of general instruction-following quality. Retain document boundaries and the exact truncation/concatenation policy. [Model card](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) [Dataset card](https://huggingface.co/datasets/Salesforce/wikitext)

Start prefill with 128 and 1,024 input tokens, batches 1 and 4, and no reused prefix. Start decode with 128 generated tokens at initial context lengths 128 and 2,048, batch one. Fix token IDs or use teacher-forced replay for the deterministic diagnostic lane, and explicitly separate it from natural autoregressive generation. The natural lane must report stopping behavior and output lengths. Do not claim teacher-forced replay measures the full sampling/application path.

For state pressure, expand context or concurrent fixed batches geometrically within the model/runtime's supported limit and a declared memory budget. Record actual allocated KV bytes and temporary memory. Stop at rejection, budget limit or allocation failure; distinguish these outcomes. A small model may never saturate a large server. That is a reason to use a separate larger checkpoint stratum, not to claim the server has no capacity bottleneck. This core tests allocation and state traffic, not production preemption or admission scheduling.

For training execution, use a separate, clearly labeled deterministic decoder fixture: six layers, hidden width 256, four attention heads, MLP width 1,024, vocabulary 4,096, sequences 128 and 512, microbatches 1 and 8, dense causal attention and AdamW with a fixed update policy. Pin positional encoding, normalization, tied-weight policy and loss reduction in its implementation manifest. This synthetic fixture avoids making full fine-tuning of the inference model a universal minimum requirement. It checks finite loss, forward agreement, gradients and complete parameter updates. It cannot certify language learning or convergence.

## BC-02 Starting vision parameters

Create a shared reference ResNet-18 adapted to CIFAR-10: a 3×3 stride-one stem, no initial max-pool and a ten-class head. Store the full architecture and a qualified trained checkpoint. Preserve a development split from training data for recipe selection and use the untouched test split for final evaluation. Do not repeatedly tune against the test set.

Use native 32×32 images for the task anchor. Diagnostic resident runs use batches 1 and 32, plus synthetic 224×224 tensors for a distinct spatial-size stratum. Outputs at altered resolutions need numerical checks, but should not inherit the native-resolution task accuracy. Upscaled CIFAR images are not evidence of real high-resolution recognition performance.

The input contrast stores the same pixel arrays as raw/predecoded tensors and lossless PNG records. Verify decoded pixel equality, record file grouping and cache state, and include normalization in the declared timing boundary. This tests one controlled decoding pipeline; JPEG, augmentation, remote object stores and large-image pipelines remain extension work.

Training execution uses the same architecture, deterministic minibatches and a fixed optimizer recipe. Sweep microbatch while maintaining the declared effective update semantics where accumulation is used. Count accumulation overhead. A short update trace checks execution and memory; a separate qualification run is required before reporting time to accuracy.

## BC-03 Starting embedding parameters

Use eight embedding tables, width 64, initial cardinality 16,384 per table, four indices per bag and a batch of 256 requests. Sum each bag, compute explicitly specified pairwise interactions, then apply a fixed small MLP. At FP32, raw table weights occupy 32 MiB; this excludes indices, outputs, optimizer state and allocator overhead. Sweep cardinality geometrically at fixed request geometry to move beyond cache on capable devices.

To test latency hiding separately, process the same 4,096-request index schedule in batches of 1, 32 and 256. Keep the total lookups and bag definitions fixed. Record per-request latency, total completion time and device traffic; the batching contrast changes available independence without changing total logical work.

Compare uniform accesses with a deterministic hot-set distribution, for example 80% of accesses to 1% of rows. Record the realized frequency distribution, unique rows touched, duplicate handling and seed. Equal lookup count does not imply equal bytes fetched from external memory. Avoid sorting away the skew contrast unless sorting is the declared intervention and its cost is included.

The required core is a numerical systems test with fixed weights. It does not have click-prediction labels or a recommendation-quality claim. A Criteo-based quality anchor and sparse optimizer update case are specialist additions when recommendation performance is the deployment question. This distinction keeps the minimum affordable without hiding what synthetic data cannot establish.

## BC-04 Starting graph parameters

Use a two-layer mean-aggregation GraphSAGE-style model with hidden width 128 and a pinned ogbn-arxiv preprocessing policy. Record directionality, self-loops, feature normalization and official split handling. Save sampled neighborhoods so that the resident compute contrast uses exactly the same messages as the complete sampling pipeline.

Start with 256 target nodes and neighbor fanouts [10,10], then increase target batch or fanout under the budget. Define sampling with or without replacement, edge deduplication and RNG state. The number of generated messages, not merely seed-node count, belongs in the work record. Sampling is included in application timing and excluded only in the explicitly labeled resident lane.

The degree experiment starts with 16,384 synthetic nodes, 131,072 directed edges and feature width 128. Generate balanced and heavy-tailed degree structures at matched node/edge counts, with a fixed policy for duplicates and self-loops. Validate sparse aggregation against a reference. Rewiring changes the learning problem, so compare numerical correctness for each graph rather than claiming equal task quality across the two graphs.

The natural task anchor requires a qualified checkpoint. If the graph backend or sampler is unsupported, retain that failure. Densifying the adjacency matrix changes storage and execution and must be a separately labeled alternative.

## BC-05 Starting tree parameters

Use XGBoost histogram construction with a pinned CPU configuration as a common reference, and supported accelerated implementations as separate routes. Start with 100 boosting rounds, depth 6 and 256 bins, a fixed seed, fixed objective and documented missing/categorical handling. These are initial diagnostic settings, not an optimized accuracy recipe.

Use Adult for a small natural task anchor with frozen preprocessing and split handling. Add a seeded synthetic classification table with 65,536 rows and 64 features, then sweep feature count, bins or depth one axis at a time. Record realized sparsity and row-length distribution when using sparse data. Do not silently treat missing values and zeros as interchangeable.

Fit time includes the declared dataset-construction boundary; report conversion separately as well. For inference, reuse the exact same fitted artifact and test batches 1 and 4,096. CPU/GPU training can produce different fitted trees even at similar quality; distinguish same-artifact inference from independently trained, quality-qualified system comparisons.

## Shared operating rules

Run each compatible case in the previous study's Track A and selected Track B configuration. Do not multiply every possible compiler/precision/backend combination into the required core. Use a fixed tuning budget, retain rejected candidates and freeze the selected configuration before final timing.

Use one common-size baseline per case and bounded stress sweeps. Record unsupported, OOM, quality failure, time-budget censoring and not attempted separately. An NPU inference route is not expected to support arbitrary backward/update operations; that fact remains visible in capability coverage without implying a defective device.

Cold/warm lifecycle checks apply wherever compilation or loading occurs. Sustained checks reuse BC-01 and BC-02 to expose power/thermal drift, with a declared maximum duration and stability criterion. Keep AC and battery modes separate. Start with three independent process runs for pilot screening, then allocate additional repetitions based on variability and the precision of the intended claim. Three runs are not a universal statistical guarantee.

The 17 case groups do not automatically include full task-quality qualification. Numerical diagnostic results may be published as such. Useful task-performance or learning-efficiency rankings require the corresponding task gate and, for training, BQ-01.
