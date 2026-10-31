# Dataset property experiment catalogue

These are proposed designs. No listed benchmark has been run. Each links dataset properties to the [priority-1 transition atlas](../bottleneck-transitions-2026-10-23/transition-atlas.md). The machine-readable [index](experiment-index.json) preserves these mappings.

## Shared protocol

Freeze model/runtime/hardware and declare the size vector. Profile achieved properties before timing. Retain cold/warm and conversion costs separately. Verify correctness or task quality, then measure operator, phase, and complete-operation time. Record failures and excluded samples. Use matched pairs and repeated runs, with ordering and operating state controlled. A null result narrows applicability; it is not a failed experiment.

### PX-01 Sequence grouping without changing records

Properties: DP-04, DP-08. Sources: S01, S02. Transitions: BT-08, BT-18.

**Invariant:** Exact sequence multiset, tokenizer, batch count and batch size. **Intervention:** Random versus length-grouped assignment. **Measure:** Padded slots, interaction count, kernels, step latency, and training updates. **Interpretation:** Reduced padding should explain a gain only if the execution path processes that padding. No gain with variable-length kernels is a useful negative control. Preserve shuffle/learning effects in a separate quality run.

### PX-02 Length variance at matched token budget

Properties: DP-04. Sources: S01, S03. Transitions: BT-06, BT-08, BT-09.

**Invariant:** Sequence count and useful-token total. **Intervention:** Different length distributions and maxima. **Measure:** Sum of squared lengths, actual attention work, padding, memory, and latency. **Interpretation:** Distinguish increased useful interactions from execution inefficiency. Repeat with fixed sampled shape/work where feasible. Synthetic text is diagnostic; natural generation and content quality need separate validation.

### PX-03 Packing with verified boundaries

Properties: DP-04, DP-09. Sources: S01, S02, S04. Transitions: BT-05, BT-08, BT-18, BT-21.

**Invariant:** Samples, intended attention/loss semantics and target quality. **Intervention:** Padded, within-batch packed, and token-budget packed execution. **Measure:** Boundary correctness, actual tokens, steps, effective batch, memory, throughput and validation. **Interpretation:** A faster epoch with fewer optimizer updates is not automatically faster learning. Reject a supposedly equivalent path if examples contaminate each other's attention or loss.

### PX-04 Sparse row permutation

Properties: DP-01, DP-08. Sources: S05. Transitions: BT-03, BT-04, BT-05.

**Invariant:** Matrix values, dimensions, nnz, dense operand and precision. **Intervention:** Row permutations with invertible output mapping. **Measure:** Cache traffic, load imbalance, kernel time and preprocessing amortization. **Interpretation:** Ordering is isolated more cleanly than in unrelated-matrix comparisons. If benefit disappears after conversion cost, restrict the claim to sufficiently reused matrices. Record numerical tolerance and output restoration cost.

### PX-05 Sparse pattern at matched nonzero count

Properties: DP-01. Sources: S05, S07. Transitions: BT-02, BT-04, BT-05.

**Invariant:** Dimensions, nnz, value distribution, dense feature width. **Intervention:** Balanced/imbalanced rows and clustered/dispersed columns. **Measure:** Actual achieved pattern, bytes, occupancy, scheduling, and sparse FLOPs. **Interpretation:** Separate imbalance from locality with factorial cases. Generated matrices change the problem; use kernel correctness, not assumed equal learning quality. Repeat selected cases on another kernel to test portability.

### PX-06 Sparse format expansion

Properties: DP-01, DP-09. Sources: S06. Transitions: BT-16, BT-24, BT-32.

**Invariant:** Logical matrix and task. **Intervention:** Supported representations or equivalent input orderings with different padding behavior. **Measure:** Dataset allocation, histogram/workspace separately, conversion, memory failures and runtime. **Interpretation:** Check whether row tails cause representation expansion. A raw CSR estimate must not stand in for quantized ELLPACK allocation. Report unsupported paths rather than silently substituting another algorithm.

### PX-07 Popularity skew with fixed allocation

Properties: DP-02, DP-03. Sources: S08, S09. Transitions: BT-03, BT-04, BT-27.

**Invariant:** Table capacity, request count, vector width, pooling and key universe. **Intervention:** Popularity concentration. **Measure:** Observed support, hot-set mass, misses, bytes, contention and tail latency. **Interpretation:** Better cache hit rate may coexist with worse shard balance. Include both inference reads and, separately, training updates; do not mix their timing. Validate the achieved distribution, especially for finite samples.

### PX-08 Temporal locality with identical frequencies

Properties: DP-02, DP-08. Sources: S09. Transitions: BT-03, BT-27, BT-31.

**Invariant:** Exact request multiset and allocation. **Intervention:** Permutations producing different run lengths/reuse distances. **Measure:** Cold/warm cache behavior and per-shard traffic. **Interpretation:** A changed hit rate despite equal frequency demonstrates the importance of order under that policy. Reordering may be unavailable online or change training dynamics; report the intended deployment and quality implications.

### PX-09 Observed cardinality versus allocated capacity

Properties: DP-02, DP-03. Sources: S08, S10. Transitions: BT-03, BT-16, BT-27.

**Invariant:** Row count, schema and lookup count. **Intervention:** Run separate fixed-allocation and capacity-scaled sweeps. **Measure:** Observed IDs, occupied hash buckets, collisions, unique batch IDs, bytes and misses. **Interpretation:** Attribute a capacity cliff to the footprint mediator. Dictionary/hash remapping can change labels or collisions; use diagnostic traces first and preserve semantic checks for learning runs.

### PX-10 Exact graph relabeling

Properties: DP-05, DP-08. Sources: S11. Transitions: BT-03, BT-26.

**Invariant:** Abstract graph, features, labels, split and sampled seed set. **Intervention:** Consistent node-ID permutations. **Measure:** Neighbor overlap, physical locality, aggregation time and reordering cost. **Interpretation:** Invert predictions to original IDs and verify equivalence. If deterministic sampling depends on IDs, replay a fixed sampled graph first; otherwise the experiment changes both sampling and ordering.

### PX-11 Degree distribution and sampling work

Properties: DP-05. Sources: S11, S21. Transitions: BT-04, BT-22, BT-26.

**Invariant:** N, E, feature width and sampler policy. **Intervention:** Graphs with different valid degree distributions. **Measure:** Selected edges, unique sampled nodes, duplicate neighbors, sampling/gather/aggregation times. **Interpretation:** Equal original graph size does not imply equal sampled work. Add fixed-subgraph replay to isolate kernel efficiency. Do not infer a quality comparison when generated topology changes label relationships.

### PX-12 Topology beyond degree

Properties: DP-05. Sources: S11, S12. Transitions: BT-26, BT-31.

**Invariant:** Degree sequence and feature dimensions. **Intervention:** Valid degree-preserving swaps with measured topology change. **Measure:** Communities, overlap, connectivity, partition cuts and communication. **Interpretation:** Validate graph constraints and mixing; a few swaps are not proof of a randomized ensemble. Use fresh partitions and fixed partitions as separate conditions. Keep semantic changes explicit.

### PX-13 Geometry at matched pixel budget

Properties: DP-06. Sources: S13. Transitions: BT-05, BT-28.

**Invariant:** Image count, useful pixel total, channels and dtype. **Intervention:** Aspect ratios and batch mixtures. **Measure:** Actual transformed/padded shapes, patch counts, interactions, kernels and workspace. **Interpretation:** Distinguish padding from extra useful work. Synthetic tensors isolate shape; real resizing/cropping changes information. Compare shape bucketing and supported packed execution without assuming identical quality.

### PX-14 Source geometry with fixed model input

Properties: DP-06, DP-07. Sources: S14, S15. Transitions: BT-22, BT-28.

**Invariant:** Final model tensor dimensions and preprocessing definition. **Intervention:** Source resolution and encoding. **Measure:** Fetch, decode, resize, transfer and model time separately. **Interpretation:** Unchanged model time with changed input time identifies a preprocessing-only effect. For exact equivalence, construct canonical decoded targets and verify them; arbitrary resizing does not preserve identical pixels.

### PX-15 Lossless encoding of identical data

Properties: DP-07. Sources: S10, S16. Transitions: BT-17, BT-22.

**Invariant:** Canonical decoded payload and order. **Intervention:** Codec/level/block size and decoder placement. **Measure:** Equality, encoded bytes, encode/decode rate, transfers, workspace and complete cadence. **Interpretation:** Test the transfer/decode break-even model. Include encoding amortization where relevant. A faster standalone decoder may still slow a model by competing for GPU or CPU resources.

### PX-16 Redundancy at matched decoded shape

Properties: DP-02, DP-07, DP-08. Sources: S10, S16. Transitions: BT-17, BT-22.

**Invariant:** Decoded dimensions, type and byte count. **Intervention:** Value distributions and run structure in controlled data. **Measure:** Codec-conditioned ratio and throughput; retain block settings. **Interpretation:** Marginal entropy and order are separate factors. A content change is not a task-equivalent dataset transformation. Confirm the mechanism with real-data encodings before recommending a production policy.

### PX-17 Encoded versus decoded cache

Properties: DP-06, DP-07, DP-08. Sources: S14, S15. Transitions: BT-03, BT-16, BT-22.

**Invariant:** Dataset, model, total cache budget and sampling policy initially. **Intervention:** Cache representation/allocation. **Measure:** Resident sample counts, misses, decode work, cold/warm epoch time and quality. **Interpretation:** Separate cache allocation from sampling-policy changes, then test their interaction. A decoded cache saves work but stores fewer samples; neither representation is universally preferable.

### PX-18 Layout without value changes

Properties: DP-09. Sources: S05, S06. Transitions: BT-02, BT-05, BT-32.

**Invariant:** Logical values, dimensions and precision. **Intervention:** Supported layouts/strides and conversion placement. **Measure:** Materialization, selected kernels, bytes and complete-operation time. **Interpretation:** Verify outputs and include repeated conversion costs. If a backend silently copies inputs, document the effective layout rather than labeling the original layout as the executed one.

### PX-19 Numerical difficulty at fixed dimensions

Properties: DP-10. Sources: S19. Transitions: BT-21, BT-25.

**Invariant:** Dimensions, solver family and stopping tolerance. **Intervention:** Controlled conditioning and preconditioner choice as separate axes. **Measure:** Residual/error, iteration count, per-iteration and total time. **Interpretation:** Equal iteration budgets answer a different question from time to tolerance. Validate actual spectra/conditioning where feasible; generator parameters alone are insufficient. Learning-quality variants require seed and tuning controls.

### PX-20 Content-dependent routing at matched lengths

Properties: DP-02, DP-04, DP-11. Sources: S17, S18. Transitions: BT-12, BT-13, BT-27.

**Invariant:** Checkpoint, tokenizer, length distribution, decoding policy and placement. **Intervention:** Task/domain composition. **Measure:** Per-expert tokens, distinct experts, local reuse, communication and latency. **Interpretation:** Domain labels are proxies; test whether routing statistics explain the effect. Replay routing diagnostically to isolate scheduling, then restore real model routing. Do not claim task equivalence or generalize across checkpoints.

## First campaign and validation gate

Begin with PX-01, PX-04, PX-08 and PX-15: each can preserve the exact underlying records or decoded values. Add PX-02, PX-05, PX-11 and PX-13 to examine changed distributions at fixed logical budgets. These latter cases require more care because useful work or semantics can change.

Before comparing hardware, require correct invariants, measured properties, appropriate quality/equivalence checks, phase attribution, repeated observations and at least one competing explanation. Mark unresolved attribution explicitly. Use held-out dataset families to test whether property-based explanations improve on size-only predictions.
