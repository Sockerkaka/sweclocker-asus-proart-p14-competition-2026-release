# Coverage map and explicit gaps

## Interpretation

This is a proposed mapping to the earlier atlas, not measured coverage. **Core** means a direct candidate test; **partial** means the core exposes only part of the transition; **extension** and **qualification** identify work outside the routine core. A transition might not occur within a particular device's feasible range.

## Bottleneck transitions

| Transition | Mechanism | Level | Owner | Scope and limitation |
|---|---|---|---|---|
| BT-01 | Dispatch to useful work | core | BC-00,BC-01 | Small graphs and completed execution; no enqueue-only timings |
| BT-02 | Weight traffic to dense arithmetic | core | BC-00,BC-01 | Row/batch reuse sweep; verify effective arithmetic |
| BT-03 | Cache to external memory | core | BC-03 | Table working set and locality; capacity may prevent a full crossing |
| BT-04 | Latency hiding to bandwidth | core | BC-03 | Independent lookups and batching; low bandwidth alone is insufficient evidence |
| BT-05 | Tile and algorithm discontinuities | core | BC-00,BC-02 | Neighboring shape/layout points and kernel identity |
| BT-06 | Weight versus KV traffic | core | BC-01 | Context/batch and phase evidence; larger scale may be needed |
| BT-07 | Growing-context decode cost | core | BC-01 | Per-step trajectory with thermal state recorded |
| BT-08 | Prefill overhead to efficient execution | core | BC-01 | Input-length and batch sweep; prefix-cache specialization is not mandatory |
| BT-09 | KV capacity and preemption | partial | BC-01,DX-05 | Core covers allocation/OOM; admission, preemption and recomputation require serving extension |
| BT-10 | Speculation benefit and overhead | extension | SX-01 | Acceptance and verifier work are absent from ordinary decode |
| BT-11 | Autoregressive versus parallel text generation | extension | SX-02 | Requires different generation algorithms and task-quality comparison |
| BT-12 | Small expert batches | extension | SX-03 | Requires actual routing and expert distribution |
| BT-13 | Expert compute to all-to-all | extension | DX-03 | Requires multi-device expert or table partitioning |
| BT-14 | Prefill/decode interference | extension | DX-05 | Requires mixed service load; separation needs appropriate topology |
| BT-15 | Stable service to queue growth | extension | DX-05 | Also executable on one device; omitted from fixed-batch core |
| BT-16 | Residency to host/storage execution | partial | BC-01,DX-06 | Core records pressure and supported offload; storage-tier behavior needs explicit extension |
| BT-17 | Hidden versus exposed transfers | core | BC-00,BC-02 | Resident/application contrast; overlap requires timeline evidence |
| BT-18 | Training utilization to activation capacity | core | BC-01,BC-02 | Update-complete microbatch sweep; no convergence inference |
| BT-19 | Exposed gradient communication | extension | DX-02 | Requires distributed execution and overlap measurement |
| BT-20 | Pipeline bubbles and microbatch loss | extension | DX-04 | Requires partitioned pipeline and full timeline |
| BT-21 | Hardware batch versus learning efficiency | qualification | BQ-01 | Full learning curves and time-to-quality repetitions |
| BT-22 | Compute to input preparation | core | BC-02 | Controlled small-image input contrast; storage realism expands in SX-10 |
| BT-23 | Compilation amortization | core | BC-00 | Cold/warm/new-signature probes and total cost |
| BT-24 | Tree histogram cache/memory | core | BC-05 | Feature/bin/depth and row-structure contrasts |
| BT-25 | Factorization efficiency/capacity | extension | SX-04 | GEMM does not cover triangular solves, conditioning or solver iteration |
| BT-26 | Graph sampling versus compute | core | BC-04 | Same sampled neighborhoods in pipeline and resident contrasts |
| BT-27 | Embedding hot set versus random access | core | BC-03 | Matched table and lookup geometry with controlled skew |
| BT-28 | Vision shape/workspace limits | partial | BC-02,SX-06 | Core covers 2D convolution; large volumes and dense outputs need extension |
| BT-29 | Denoising versus fixed stages | extension | SX-05 | Requires complete generative-image pipeline |
| BT-30 | Burst versus sustained operation | core | BC-01,BC-02 | Shared sustained protocol; stability may remain unestablished within budget |
| BT-31 | NUMA/local versus remote traffic | extension | DX-06 | Requires multi-domain topology or explicit heterogeneous memory route |
| BT-32 | Fast path versus fallback | core | BC-00 | Placement audit applies to all modules, including internal provider partitions |

## Dataset properties

| Property | Category | Core owner | Extension or qualification | Meaning of coverage |
|---|---|---|---|---|
| DP-01 | Sparsity | BC-04,BC-05 | SX-03,SX-04 | Structural sparsity and row distribution; arbitrary learned weight sparsity remains separate |
| DP-02 | Skew | BC-03,BC-04 | SX-03 | Hot-set and degree skew; expert-routing skew is not implied |
| DP-03 | Cardinality | BC-03,BC-05 | DX-03 | Table/category footprint and encoding behavior |
| DP-04 | Sequence lengths | BC-01 | SX-07,DX-05 | Fixed lengths and state growth; service length mixtures extend coverage |
| DP-05 | Graph structure | BC-04 | DX-03 | Degree and sampling; dynamic/heterogeneous graph breadth is not complete |
| DP-06 | Image geometry | BC-02 | SX-05,SX-06 | 2D spatial sweep; video and volumes require additional tests |
| DP-07 | Compressibility | BC-02 | SX-10 | Lossless input contrast only; broad compression/entropy sweep is outside core |
| DP-08 | Locality | BC-03,BC-04 | DX-06 | Lookup reuse and sampled feature access; remote tiers extend it |
| DP-09 | Layout | BC-00,BC-02 | SX-04 | Strides, reorders and dense spatial formats; sparse-format conversion needs specific cases |
| DP-10 | Learning difficulty | none | BQ-01 | Short execution tests do not establish convergence behavior |
| DP-11 | Conditional routing | none | SX-01,SX-03 | Acceptance and expert imbalance require real conditional work |

## Removal consequences

Removing BC-00 leaves weaker causal controls and increases the chance that timing or placement errors masquerade as hardware behavior. Removing BC-01 loses persistent sequence state and the prefill/decode distinction. Removing BC-02 loses spatial kernels and the primary real input-pipeline contrast. Removing BC-03 loses a clean categorical-table locality experiment. Removing BC-04 loses neighborhood generation and topology-dependent imbalance. Removing BC-05 loses classical histogram construction and traversal.

These are design reasons to retain modules. They are not a proof that no alternative workload could cover the same mechanisms more cheaply. The pilot must compare actual alternatives rather than declaring each selected module essential by assigning it a unique label.

## Partial coverage is not completion

A synthetic sparse matrix multiply can help explain graph aggregation but does not replace sampling. A single-process transformer can expose KV allocation but not serving admission policy. A lossless image decode test does not characterize a distributed storage system. A few training steps do not cover statistically inefficient batch scaling. Those distinctions are preserved in the structured map so a future dashboard cannot turn every nonempty cell into a full-coverage checkmark.

Coverage percentages should be reported only for a specified scope and evidence level. The number of atlas rows is not a natural weighting scheme: several LLM-specific transitions and one tree transition should not automatically determine the suite's importance weights. Use domain priorities and failure consequences, then show sensitivity to alternative weights.
