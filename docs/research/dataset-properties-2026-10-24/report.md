# Dataset properties that change ML performance beyond dataset size

## 1. Main findings and scope

Research cutoff: 24 October 2026. The research question is: **which properties explain performance differences after accounting for dataset size, and through which mechanisms?**

The strongest answer is not a ranking of datasets. It is a set of conditional relationships between data, representation, access patterns, and execution. Two equally large datasets can require different arithmetic, produce different cache behavior, distribute work differently across devices, or require different numbers of training updates. Even the same exact records can run differently when reordered or encoded differently.

Seven property families are central: sparsity, skew, cardinality, sequence lengths, graph degree/topology, image resolution/geometry, and compressibility. Ordering/locality, layout/dimensionality, numerical/statistical difficulty, and model-dependent routing are additional controls. Their importance depends on which algorithm actually consumes them.

| Finding | Evidence or reasoning | Implication for the catalogue |
|---|---|---|
| Nonzero count alone does not explain sparse-kernel speed | Row-permutation experiments preserve matrix dimensions and entries while changing execution locality/balance | Store pattern and ordering descriptors |
| Equal useful token counts need not imply equal attention work | Attention interaction counts depend on individual sequence lengths | Store length distribution and second moment |
| Cardinality, frequency skew, and temporal locality are distinct | Embedding-placement and scheduling studies exploit different access statistics | Store all three, plus pooling and coverage |
| Graph counts and mean degree omit topology and sampling effects | Reordering studies and sampling-work accounting | Store degree tails, overlap, ordering, and sampled-frontier statistics |
| Equal pixel budgets can generate unequal padded shapes | Geometry accounting and variable-resolution model research | Store original, decoded, resized, padded, and patch-level shapes |
| Smaller encoded data can take longer to feed a model | Transfer/decode tradeoff; data-pipeline studies | Store codec and decode cost alongside compression ratio |
| A property's effect may vanish after preprocessing | Fixed-shape dense execution can erase upstream shape differences | Identify the stage where each property remains visible |

The direct experiments and their limitations are discussed below, with sources near the relevant claims. General equations and toy examples are analytical constructions under stated assumptions; they are not new hardware measurements. The [evidence ledger](evidence-ledger.md) distinguishes inspected methods from abstract-only evidence.

## 2. Replace dataset size with a declared size vector

### 2.1 Four layers of description

A useful dataset record separates:

1. **Logical data:** records, feature values, sequences, graph structure, images, labels.
2. **Representation:** tokenization, sparse format, encoding, precision, dictionary/hash mapping, tensor layout.
3. **Execution trace:** batching, padding, packing, ordering, sampling, partition assignment, generated outputs.
4. **Measured system response:** time, traffic, cache misses, allocation, utilization, energy, and quality.

Confusing these layers makes explanations circular. A cache-hit rate is a response to data and policy, not an intrinsic property of the dataset. A tokenizer-specific length distribution is a representation property. GPU memory usage is not a substitute for logical cardinality. The taxonomy therefore records the measurement stage and any dependency on model or execution policy.

### 2.2 What can actually be held constant?

For each experiment, declare the relevant vector:

`N_records, N_logical_elements, N_tokens_useful, N_tokens_padded, nnz, N_nodes, N_edges, N_pixels_decoded, bytes_decoded, bytes_encoded`.

Not every coordinate applies. Some cannot remain fixed when the property changes. At fixed matrix dimensions, changing density changes nnz. At fixed image count, changing average area changes pixels. A comparison can still be useful, but it must explain whether the performance effect comes from extra useful work, execution inefficiency, or both.

Three useful estimands are:

- **Total property effect:** keep task and appropriate logical size fixed; allow representation, work, and traffic to mediate the effect.
- **Efficiency effect at matched work:** also match the relevant work budget, then examine scheduling/locality/implementation differences.
- **Representation effect:** keep decoded values fixed and change encoding or layout, measuring conversion and execution separately.

Conditioning on a mediator changes the question. For example, fixing encoded bytes while studying compressibility removes an important path by which compressibility affects I/O. Similarly, fixing attention FLOPs while studying length distributions removes their nonlinear-work effect. These are valid secondary experiments, not interchangeable controls.

### 2.3 The causal claim must be narrower than the correlation

Comparing two named datasets at equal file size rarely isolates one property. They may differ in schema, preprocessing, task difficulty, labels, and cache state. Prefer transformations of the same data where possible. For transformations that change semantics, use them as diagnostic workloads and retain a separate real-task validation.

Record the chain `property → work/access pattern → implementation behavior → resource demand → objective`. Support each link with either direct measurement, a clearly stated analytical model, or a qualified inference. Better prediction from property descriptors is useful evidence, but it does not independently prove causality.

## 3. Sequence lengths and their distribution

### 3.1 The descriptors that matter

Record sequence count; useful token total; tokenizer and template revision; minimum, mean, standard deviation, quantiles, and maximum length; truncation; input/output length correlation; and per-batch maxima. For training, distinguish sequence length from supervised-token count: prompt tokens can participate in computation while having zero loss weight.

Length histograms alone do not determine padding because grouping matters. The same records, shuffled differently, can create different batch maxima. Also record packing boundaries, attention masks, positional resets, and the number of sequences per optimizer update.

For lengths `l_i` in a batch of b sequences, conventional padding to the maximum gives:

`useful tokens U = sum(l_i)`

`processed token slots P = b × max(l_i)`

`padding amplification A_pad = P/U`.

This predicts avoidable token slots, not exact runtime. Kernels may skip padding, and launch, layout, or compilation effects can change the cost per slot.

### 3.2 Equal tokens can still mean unequal useful work

For independent full bidirectional attention sequences, the leading interaction count is `sum(l_i²)`. With fixed sequence count b and mean length mu:

`sum(l_i²) = b × (mu² + variance(l))`.

Thus length variance changes useful attention work even without padding. For causal attention, the corresponding ideal interaction count is `sum[l_i(l_i+1)/2]`; actual kernels may execute masked tiles. Sliding windows and other attention patterns require different counts.

**Analytical example:** four sequences of length 256 and lengths `[128,128,128,640]` both contain 1,024 tokens. Their full-attention interaction counts are 262,144 and 458,752: a 1.75× difference. Padding the second batch produces 2,560 token slots, compared with 1,024 for the first. This separates a genuine-work difference from padding waste.

Packing must preserve intended boundaries. A dense masked attention implementation can still compute interactions across packed blocks before masking them; a variable-length kernel may skip them. Therefore a packed tensor's total length does not alone specify executed work.

### 3.3 What experiments establish

Krell and colleagues study BERT packing on IPU-M2000 hardware. Their table reports about 1.91× throughput improvement for one packing configuration, combining packing efficiency with measured cycle overhead. Their training analysis also adjusts accumulation or optimizer settings because packing changes effective batch. This is evidence for padding removal under specified execution conditions, not a universal GPU speedup. [Efficient Sequence Packing](https://arxiv.org/html/2107.02027v2).

Kundu and colleagues compare 20K-example FLAN, OrcaMath, and code subsets on eight A100-80GB GPUs. Their results distinguish offline maximal packing from online mini-batch packing: the former can change update count and validation loss. For Llama-2 on OrcaMath, the table reports 1,269 versus 1,746 tokens/s for padding versus mini-batch packing, with validation losses 0.458 and 0.459. The comparison supports a conditional efficiency gain, not dataset-independent benefit. [Packing with Flash Attention](https://arxiv.org/html/2407.09105v2).

Prepacking targets inference prefill with variable prompt lengths, providing another application of packing. Its comparator is a padding-based Hugging Face path; that does not establish the same gain against an already efficient variable-length server. [Prepacking](https://arxiv.org/abs/2404.09529).

Current Transformers documentation explicitly distinguishes boundary handling for ordinary attention from linear-attention and convolutional models. Position resets alone are not a universal isolation mechanism. Freeze the implementation and verify boundary behavior rather than copying an older packing recipe. [Padding-free training documentation](https://huggingface.co/docs/transformers/main/padding_free).

### 3.4 Benchmark implications

Use three contrasts: equal count/total tokens with different length variance; the identical sequence multiset with different grouping; and the identical batches with padded versus validated variable-length execution. Record useful-token throughput, actual processed slots, estimated interactions, peak memory, complete step time, and optimization progress.

For serving, add input/output joint distributions and arrivals. A few long generations can retain KV state and alter the batch mix; externally forcing output length is a diagnostic change. Separate queueing from model time. The relevant priority-1 links are BT-06–09, BT-14–15, and BT-18.

## 4. Sparsity includes structure and representation

### 4.1 Zeros are not necessarily skipped work

Density is `nnz/(rows×columns)`, but specify whether nnz counts stored entries or mathematically nonzero values. Sparse files may contain explicit zeros or duplicate indices. Canonicalization, sorting, and duplicate reduction can alter both storage and numerical accumulation order.

A dense kernel may execute the same arithmetic for a zero and a nonzero input. Sparse speedups require a suitable representation and kernel; structured accelerator paths may require particular patterns, shapes, or precisions. Input sparsity should not be conflated with parameter pruning or activation sparsity.

Important descriptors include per-row and per-column nnz distributions; empty-row fraction; maximum/mean row length; block occupancy; column-distance distributions; cross-row overlap; index width; and persistence of the sparsity pattern across steps. A global density scalar misses all of these.

### 4.2 Storage and scheduling explain different effects

For a simplified CSR matrix with r rows, z stored entries, value width v bytes, column-index width c, and row-pointer width p:

`M_CSR ≈ z(v+c) + (r+1)p`.

For a simple constant-stride ELLPACK representation with maximum row occupancy k_max:

`entry slots ≈ r × k_max`; `slot amplification ≈ k_max / mean(row_nnz)`.

These are representation models, not universal library allocation formulas. Blocked and sliced formats, quantization, and alignment modify them. With fixed dimensions and nnz, changing row imbalance can leave CSR payload roughly unchanged while increasing constant-stride padding substantially.

XGBoost's current GPU documentation directly describes this concern: its quantized ELLPACK representation becomes less memory-efficient when maximum row length greatly exceeds the average. It also distinguishes dataset storage from histogram/workspace allocations. This is implementation evidence that row distribution matters beyond total nnz, not a measured crossover for every boosting system. [XGBoost GPU memory documentation](https://xgboost.readthedocs.io/en/stable/gpu/).

### 4.3 Stronger evidence from permutation controls

Mehrabi and colleagues evaluate row permutations on 1,688 SuiteSparse matrices using GV100 and RTX 2080 Ti GPUs. Their study preserves dimensions and entries while changing ordering, and reports an average 1.4× gain for the best permutation over plain CSR. This is an oracle-selected result; their predictor approximates it. The selected corpus excludes non-square and larger matrices, and reordering costs require amortization. [Sparse row-permutation study](https://d1qx31qr3h6wln.cloudfront.net/publications/ISPASS_2021_Sparse_Row_Permutations.pdf).

The 2026 RSH-SpMM preprint explores a hybrid treatment of dense fragments and irregular rows. It reinforces structure-aware implementation as a current research direction. Its abstract-level evidence here does not establish a portable speedup or replace a full reproduction. [RSH-SpMM](https://arxiv.org/abs/2603.08734).

### 4.4 Tests and counterexamples

First permute the same matrix and undo the output permutation. This isolates ordering more cleanly than generating a new matrix. Next generate equal-shape/equal-nnz matrices with different row distributions and block occupancy. These change structure and possibly mathematical behavior, so evaluate kernel correctness separately from downstream learning quality.

Compare dense and sparse paths at matched values, including conversion time and reuse count. A sparse advantage may disappear for small matrices, changing patterns, or large metadata overhead. A permutation may improve load balance but worsen locality. The catalogue should preserve those reversals rather than seeking one universally best format. Link to BT-02–05, BT-24, and BT-32.

## 5. Frequency skew and temporal locality

### 5.1 Describe concentration without assuming a distribution

For key probabilities p_i, useful summaries include top-k access mass, the smallest hot set covering a target fraction of accesses, entropy, and concentration `sum(p_i²)`. A fitted Zipf exponent is meaningful only with a specified fitting range, treatment of zero/unseen keys, and fit diagnostics. Different distributions can share the same exponent estimate or entropy.

Frequency skew describes how often keys occur. Temporal locality describes when they recur. Two traces can have identical key counts and cardinality but radically different reuse distances. Record both per-feature statistics and their changes across time windows.

For a static cache containing the c most popular equal-sized keys, the ideal hit probability is `sum_{i=1..c} p_(i)`, ignoring cold starts and policy overhead. This is an upper-reference model for that static placement, not a prediction for LRU or a distributed cache.

**Analytical example:** with 1,000 keys and a cache holding 100, a uniform distribution yields 10% hit probability for any fixed 100-key cache. A distribution assigning 90% of accesses to those 100 keys yields 90%. Request count and allocated table size can be identical, yet expected misses differ ninefold. Actual bytes and time depend on cache policy, updates, coalescing, and overlap.

### 5.2 Why more skew is not always better

Concentration can increase reuse while worsening synchronization, shard balance, atomic contention, or hot-expert load. The relevant resource unit matters: a hot key cached on every device differs from a hot key owned by one remote shard. Training updates introduce write coherence and synchronization that inference-only lookup tests omit.

Herald studies embedding scheduling in distributed recommendation training and reports reduced embedding transmissions with improved end-to-end throughput. Its intervention changes placement and synchronization planning, not the dataset's intrinsic popularity distribution. It supports access-aware scheduling as a mechanism while leaving pure skew attribution to controlled follow-up tests. [Herald, NSDI 2024](https://www.usenix.org/conference/nsdi24/presentation/zeng).

### 5.3 A practical experimental separation

Use a fixed table and request budget. First vary popularity while holding key-universe size and pooling length fixed. Then permute the exact same request multiset to change locality. Finally change sharding/replication with the same trace. Measure cache hits, unique rows accessed, traffic by tier, per-device load, update contention, and latency distribution.

Include a uniform and a concentrated case, but do not declare uniform random data a realistic worst case for every system. It can remove temporal correlations, update conflicts, and clustered bursts that matter in production. The relevant transitions are BT-03–04, BT-13, BT-27, and BT-31.

## 6. Cardinality is distinct from allocated capacity

### 6.1 Four cardinalities should be recorded

For categorical features, distinguish the possible universe, distinct values observed in the selected dataset, distinct values in a time window/batch, and allocated representation capacity. With hashing, also record hash function, bucket count, observed occupied buckets, and collisions where measurable. Missing-value and out-of-vocabulary handling add further categories.

For a direct embedding table with C rows, dimension d, and element width s, weight storage is approximately `Cds`. Training can add gradients and optimizer state. But a fixed hash-table allocation may keep physical capacity constant as observed cardinality changes. Conversely, a dictionary rebuilt from each subset changes model capacity when data cardinality changes.

Under independent requests with key probabilities p_i, the expected number of unique keys in m draws is:

`E[unique] = sum_i [1 − (1−p_i)^m]`.

For uniform C keys this becomes `C[1−(1−1/C)^m]`. The expression explains duplicate-access opportunity, but not whether a kernel actually deduplicates or caches those accesses. Correlated draws require empirical traces.

### 6.2 Published evidence and its boundary

RecShard uses feature-frequency distributions, pooling factors, coverage, and hashing information to place embedding rows across memory tiers. Its ablation reports 353M slower-tier accesses with the full feature set versus 1.63B using only frequency distributions in the studied RM3 run. Its timing evaluation isolates embedding sections rather than measuring a whole-model speedup directly. This supports a multi-property profile; frequency alone was insufficient in that setting. [RecShard](https://cs.stanford.edu/people/trippel/pubs/RecShard-Sethi-ASPLOS-22.pdf).

Cardinality also affects encoded storage. Parquet's dictionary encoding may fall back to plain encoding when the dictionary grows too large. That is a representation transition: logical row count can stay constant while bytes and decode behavior change. The threshold belongs to the writer/configuration rather than to cardinality universally. [Parquet encoding specification](https://parquet.apache.org/docs/file-format/data-pages/encodings/).

### 6.3 Benchmark implications

Run two distinct cardinality experiments: fixed allocated table with changing observed keys, and capacity-scaled table with changing keys. In the latter, report the footprint change as a mediator. Pair cardinality with skew and locality rather than assuming these remain constant after filtering or hashing.

For tree methods, distinguish raw distinct values from quantized bins and categorical encoding strategy. A larger raw cardinality may have little effect after fixed-bin quantization, or may trigger a different categorical path. Inspect the actual representation before attributing a result.

For real datasets, a random small subset typically misses rare keys. It is not a miniature with the same cardinality ratio, frequency tail, or temporal structure. Record the selection procedure and estimate uncertainty rather than projecting full-dataset behavior from a convenient sample. Link to BT-03, BT-16, BT-24, and BT-27.

## 7. Graph degree, topology, and sampled work

### 7.1 Node and edge counts are only the beginning

For an undirected graph, mean degree is fixed by `2E/N`. At matched N and E, mean degree cannot be an independent explanatory variable; degree variance, tails, hubs, and topology can. For directed graphs, keep in-degree and out-degree separate. Record self-loops, duplicate edges, direction conversion, edge types, and whether counts refer to logical edges or stored adjacency entries.

Other useful properties are community structure, clustering, assortativity, overlap of sampled neighborhoods, component sizes, partition cut fraction, and node-ID ordering. Feature width and edge-feature width remain separate workload dimensions.

Node relabeling preserves the abstract graph but changes its memory layout. Degree-preserving rewiring preserves a degree sequence while changing topology and potentially labels' meaning. These are different interventions and should never share an undifferentiated “reordered graph” label.

### 7.2 A fixed graph size does not fix sampled work

For one-hop sampling without replacement that takes up to f neighbors per seed, a simple selected-edge count is `sum_seed min(degree(seed), f)`. Multi-hop sampling adds deduplication, frontier overlap, and policy-specific effects. Replacement sampling has different accounting.

**Analytical example:** a six-node cycle and a six-node star with one additional leaf-to-leaf edge both have six edges. Their degree sequences are `[2,2,2,2,2,2]` and `[5,2,2,1,1,1]`. Sampling up to two neighbors from every node selects 12 versus 9 directed seed-neighbor incidences. Equal N and E did not fix useful sampled work.

A clean follow-up can replay fixed sampled subgraphs to isolate aggregation efficiency, then restore real sampling for end-to-end validation. Report original and sampled graph properties separately.

### 7.3 Evidence for ordering and structure

GNNAdvisor uses graph and model properties to adapt GPU execution. Its community-aware node-renumbering analysis distinguishes already localized graphs from irregular orderings that can benefit from reordering. This is evidence for conditional locality effects; its complete system speedup also includes other optimizations and cannot all be attributed to graph order. [GNNAdvisor](https://arxiv.org/html/2006.06608v3).

NetworkX documents a degree-preserving double-edge-swap operation. It is a useful implementation starting point for controlled topology experiments, but successful swaps alone do not establish uniform sampling over graphs or preservation of connectivity and learning semantics. Validate those separately. [Double-edge-swap documentation](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.swap.double_edge_swap.html).

### 7.4 Benchmark implications

Use three levels: exact relabeling with consistently permuted features/labels; matched-N/E graphs with different degree tails; and degree-preserving rewiring with topology metrics measured before/after. For full-model comparisons, retain accuracy and split validity. Include sampling, gathering, transfer, aggregation, and synchronization in phase traces.

A high-degree hub can increase imbalance, but overlap around hubs can also increase reuse. Community structure can reduce cross-partition traffic under a suitable partitioner while making naive partitions uneven. These competing mechanisms are why degree alone should not predict a universal performance direction. Link to BT-04, BT-22, BT-26, and BT-31.

## 8. Image resolution, aspect ratio, and modality geometry

### 8.1 Record every stage of the shape

An image has an encoded size, decoded dimensions, crop/resize dimensions, padded batch dimensions, and model patch/token dimensions. They are not interchangeable. Original resolution may affect decoding but become invisible to a model that always receives the same 224×224 tensor.

For a patch-based model, a simplified padded patch count is `ceil(H/p_h) × ceil(W/p_w)`. The exact preprocessing and boundary policy determine whether that expression applies. Global attention work grows with the square of token count, while convolutions, windowed attention, and factorized video attention have different dependencies.

For video, add frame count, frame rate, codec/GOP structure, temporal sampling, and audio alignment. For volumes, record all spatial dimensions, channels, patch overlap, and stitching. These extend the geometry family rather than creating a new category for every dataset name.

### 8.2 Equal pixels do not guarantee equal execution shapes

**Analytical example:** two 256×256 images and a pair of 128×512 and 512×128 images each contain 131,072 pixels. If each pair is padded to its maximum height and width, the square pair needs 131,072 slots while the mixed-aspect pair needs 524,288: four times as many. This assumes rectangular batch padding with no ragged optimization; it is not a measured model slowdown.

Even at equal unpadded area, patch-boundary rounding and channel alignment can change kernel shapes. The mapping from pixel budget to attention work also depends on the distribution of per-image token counts, just as text attention depends on individual lengths.

### 8.3 What variable-resolution research shows

NaViT combines patch packing, variable resolution, and model changes to process images of different shapes. Its experiments include compute-matched training comparisons, and its method discusses residual padding and extra masked attention work. These results establish a viable system for geometry-aware processing; they do not isolate an aspect-ratio-only speedup because sampling, token dropping, and architecture also change. [NaViT](https://arxiv.org/html/2307.06304v1).

The experimental distinction is therefore between geometry as a property and the policy used to accommodate it. Compare fixed-resize, shape-bucketed, padded, and supported packed paths with explicit quality criteria. A crop or lower resolution can make execution faster by removing information; that is a quality/cost tradeoff rather than pure efficiency.

### 8.4 Benchmark implications

First use synthetic tensors for matched-pixel shape tests. Then use actual images to include decoding and semantic effects. For original-resolution questions, hold the final model tensor fixed and time decode/resize separately. For model-shape questions, hold preprocessing conditions fixed and vary final geometry.

Measure useful versus padded pixels/tokens, selected kernels, workspace, peak memory, decode/preprocess time, and quality. A result with no model-time difference after fixed resizing is informative: it identifies where the property stops affecting execution. Link to BT-05, BT-22, BT-28, and BT-29.

## 9. Compressibility and the cost of representation

### 9.1 Compressibility is conditional on a codec

Define compression ratio here as `R = decoded bytes / encoded bytes`. Record codec, level, block/window size, dictionary, row/page grouping, data type, metadata overhead, and decoder implementation. Byte entropy alone cannot predict the behavior of every codec: order, repeated substrings, numerical structure, and block boundaries matter.

Distinguish lossless representation changes from lossy data changes. Re-encoding an already lossy JPEG as lossless preserves the decoded JPEG pixels, not the pre-JPEG original. A fair lossless comparison starts from a defined canonical decoded payload and checks equality after decoding.

### 9.2 A transfer saving can be outweighed by decoding

For decoded payload U, transfer bandwidth B, compression ratio R, and decoder throughput D measured in decoded bytes/s, a serial screening model gives:

`T_raw = U/B`

`T_compressed = U/(RB) + U/D`.

Ignoring fixed costs, compression helps when `D > RB/(R−1)`. If read and decode overlap perfectly, the steady-state interval instead approaches their maximum, subject to shared resources and startup. If compression is performed during the job, include its cost and reuse count.

**Hypothetical calculation:** with R=4 and D=2 GB/s, compression is faster than raw transfer over a 1 GB/s link in the serial model, but slower over a 10 GB/s link. The data and compression ratio are identical; the hardware balance changes the result. GPU decoding may also compete with model execution or consume workspace, so standalone decode throughput is insufficient.

### 9.3 What end-to-end studies establish

FFCV combines storage format, caching, preprocessing, and scheduling. Its examples use different mixes of JPEG-compressed and decoded images according to memory and processing constraints. This supports treating representation placement as part of the input pipeline; its overall gains cannot be attributed solely to compressibility. [FFCV](https://arxiv.org/html/2306.12517v1).

Seneca, published at FAST 2026, studies cache partitioning among encoded, decoded, and augmented forms. Its evaluation spans multiple datasets and hardware setups and distinguishes cold from warm epochs. The reported improvements bundle cache allocation and sampling policy; they are not controlled estimates of content entropy's effect. [Seneca](https://www.usenix.org/system/files/fast26-desai.pdf).

nvCOMP documents multiple GPU lossless codecs and algorithm choices. Their availability supplies candidate implementations, not a guarantee that accelerator decoding improves a given ML workload. Profile decoder placement, overlap, and resource contention. [nvCOMP documentation](https://docs.nvidia.com/cuda/nvcomp/).

### 9.4 Benchmark implications

Use two different experiments: identical decoded data under different encodings, and controlled data with the same shape/type but different redundancy. The former isolates representation; the latter changes content and must retain a separate quality check if used for learning.

Measure encoding cost, decoded equality, storage reads, transfer, decoding, preprocessing, cache residency, and complete batch cadence. Include encoded and decoded cache states. Preserve order when testing codecs unless order is the declared intervention. Link to BT-16–17 and BT-22–23.

## 10. Additional properties needed to avoid mistaken attribution

### 10.1 Ordering and locality belong in their own category

Changing record order preserves a multiset but can change cache reuse, file reads, compression, batching, and optimization trajectory. It is among the cleanest systems interventions when outputs are permutation-equivariant and state can be controlled. It is less clean for sequential training or time-dependent tasks.

For cache studies, define reuse distance precisely: count distinct keys since the previous occurrence, with a separate category for first access. Time since last use is a different measure. Record the aggregation unit—ID, row, cache line, block, or file—and the trace window. A short trace can make recurring keys appear to be one-time accesses.

For ordering interventions, evaluate both cold and warm states and distinguish preprocessing reuse from runtime benefit. A globally sorted dataset can improve locality but remove training shuffle or leak a future ordering assumption into an online workload. Keep those conditions visible.

### 10.2 Layout and dimensionality modify how other properties appear

The same logical values may be contiguous, strided, transposed, padded, or materialized into another layout. Feature width changes vectorization and traffic per access. A categorical lookup of 16 values differs from one of 256 even with identical key distributions. Sparse pattern studies should therefore fix dense feature width initially and repeat selected contrasts at other widths.

Layout conversion is an implementation decision, not an intrinsic statistical property. Record whether conversion is one-time, per epoch, per batch, or fused. Report complete-job benefit when preprocessing is substantial. Synthetic tensors should reproduce strides and alignment, not just element counts.

### 10.3 Numerical and learning difficulty change work to completion

A fixed number of iterations can hide differences in convergence. Ill-conditioning, noise, class imbalance, separability, and missingness can change the work required to reach a meaningful tolerance or quality target. They can also alter a learned tree's shape or a dynamic model's execution path.

GPyTorch's BBMM work includes preconditioning to accelerate iterative inference. It illustrates why iteration count and solver tolerance belong alongside matrix dimensions. The appropriate comparison is time to matched numerical or predictive accuracy; neither equal n nor equal iteration count settles the question. [GPyTorch](https://arxiv.org/abs/1809.11165).

Avoid asserting a universal direction for “harder data.” A training run can converge differently without changing per-step execution at all. Conversely, more diverse content can alter routing while leaving measured validation difficulty similar. Record learning and systems outcomes separately.

### 10.4 Content-dependent routing needs a model-conditioned profile

For dense fixed-shape execution, changing ordinary input values may leave kernel work approximately unchanged. Conditional computation can violate that expectation. For MoE, content influences expert selection, which can affect cache locality, per-device work, and communication despite matched token lengths.

A 2026 MoE characterization reports domain-conditioned expert activation across code, math, chat, and general workloads. The inspected abstract supports including domain and routing traces as variables, but does not establish a size-controlled causal effect for this catalogue. [Expert activation patterns](https://arxiv.org/abs/2604.23150).

A separate study, revised in 2026, distinguishes local routing consistency from load balance across 20 MoE models. Its findings caution that cache-friendly local routing and balanced instantaneous work need not coincide. [Local routing consistency](https://arxiv.org/abs/2505.16056).

Treat expert-activation statistics as **dataset × model × decoding-policy** properties. They are not reusable dataset metadata independent of the checkpoint. Match length and generation controls, record expert histograms and placement, and preserve content-quality differences rather than attributing everything to domain labels.

## 11. An operational taxonomy for the catalogue

The structured taxonomy uses eleven IDs. The first seven are the requested core; the remainder describe controls and interactions.

| ID | Family | Minimum useful descriptors | Stage dependence |
|---|---|---|---|
| DP-01 | Sparsity | Logical/stored nnz, row distribution, block occupancy, format/index widths | Input and representation |
| DP-02 | Skew | Top-k mass, hot-set coverage, concentration, time-window drift | Access distribution |
| DP-03 | Cardinality | Observed, allocated and per-batch unique counts; hashing | Data and representation |
| DP-04 | Sequence lengths | Count, sum, sum of squares, quantiles, batch maxima, supervised tokens | Tokenizer and execution policy |
| DP-05 | Graph structure | Degree distributions, topology, ordering, sampled overlap | Graph and sampling policy |
| DP-06 | Image/volume geometry | Source/final shapes, aspect ratios, pixels, patch counts, padding | Decode, transform and model |
| DP-07 | Compressibility | Codec-conditioned ratio, block size, encode/decode costs | Representation and hardware |
| DP-08 | Locality and ordering | Reuse distance, run lengths, overlap, order provenance | Trace and policy |
| DP-09 | Dimensionality and layout | Feature widths, dtype, strides, contiguity, layout conversion | Representation |
| DP-10 | Numerical/statistical difficulty | Conditioning/tolerance, label distribution, quality trajectory | Data, solver and learning setup |
| DP-11 | Conditional routing | Per-expert load, local consistency, cross-device fraction | Data, model and decoding |

Descriptors need units and definitions. “Skew=1.2” is inadequate unless it specifies a fitted distribution and procedure. “Length=2K” is inadequate without distinguishing cap, mean, maximum, and padded length. “Sparse=95%” is inadequate without dimensions, stored entries, and zero semantics.

The [JSON taxonomy](property-taxonomy.json) records metric names, invariants, candidate mechanisms, confounders, evidence references, and priority-1 transition IDs. It is a proposed catalogue ontology supported by this synthesis, not an externally standardized vocabulary.

### 11.1 Property measurement has its own cost

Exact cardinality, full reuse-distance traces, graph clustering statistics, and compression sweeps can be expensive. Begin with cheap counts and sampled distributions, then refine only where they affect a hypothesis. Store whether a measurement is exact, sampled, estimated, or source-reported, along with sample design and uncertainty.

Sampling must fit the property. Uniform record sampling can distort rare-key tails; induced graph samples change degrees; short time windows miss long reuse distances. A source paper's success with a small sample fraction does not prove that fraction is sufficient for another distribution or metric. Validate estimates against larger samples before using them to choose hardware or shard placement.

## 12. Candidate datasets and controlled generators

No candidate below has been downloaded or profiled in this study. Documentation establishes what a source contains, not the numerical property profile of a future selected subset. Freeze revision, split, preprocessing, and license/access conditions before implementation.

| Candidate | Why it belongs | Initial scope and important limitation |
|---|---|---|
| Controlled token-length generator | Exact count, token budget, and variance controls | Systems diagnostic; synthetic content does not validate learning or natural stopping |
| OrcaMath | Question/answer text suitable for separate input and target profiles | Tokenize a fixed subset and template; character lengths on the card are not token lengths |
| FLAN task mixtures | Heterogeneous instruction formats and lengths | Specify mixture, task selection and templates; “FLAN” is not a unique immutable file |
| Controlled categorical traces | Independent cardinality/skew/order sweeps | Keep generated support and observed cardinality separate; validate achieved distributions |
| Criteo click logs | Real categorical features, missingness, chronological ordering | Use documented day windows; hashed categories and sampling affect interpretation |
| SuiteSparse matrices | Real sparse structures with searchable shape/nnz metadata | Download availability currently constrained; start with generators or already available licensed copies |
| OGB node-property datasets | Graphs with features, tasks and defined splits | Respect directed/undirected and stored-edge conventions; begin small before papers100M |
| Controlled graph families | Exact N/E and degree/topology interventions | Check graphical validity, connectivity and whether task semantics survive changes |
| Open Images | Real image geometry and multiple annotation types | Profile a bounded revision/subset; annotation count is not image count or decoded size |
| Canonical synthetic arrays/images with lossless encodings | Equal decoded payload across codecs | Establishes representation tradeoffs; real-content validation still required |

The OrcaMath card exposes question/answer fields and dataset metadata. The FLAN repository documents task/mixture construction; neither replaces a tokenizer-specific profile. [OrcaMath](https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k), [FLAN](https://github.com/google-research/FLAN).

Criteo documents 13 integer and 26 categorical fields, hashed categorical values, missing entries, and chronological rows across day files. Its release uses subsampling, so observed frequencies are not an unqualified production traffic distribution. [Criteo dataset documentation](https://ailab.criteo.com/download-criteo-1tb-click-logs-dataset/).

OGB explicitly warns that undirected graphs loaded with bidirectional adjacency can have twice the listed logical edge count. Preserve this distinction when matching graph sizes. [OGB node datasets](https://ogb.stanford.edu/docs/nodeprop/).

On 24 October 2026, SuiteSparse's official site displayed an alert dated 16 October saying matrix-file downloads were unavailable because of excessive traffic. Metadata remained visible. Do not build an immediate acquisition plan that assumes those files are accessible. [SuiteSparse availability and metadata](https://sparse.tamu.edu/).

Open Images documents multiple annotation types and releases. Treat the selected image manifest, task annotations, and transformations as separate versioned inputs. [Open Images](https://storage.googleapis.com/openimages/web/index.html).

### 12.1 Select by coverage, not popularity

Choose candidates that add a new property regime or a useful control. A second enormous text dataset with the same effective length distribution may add less explanatory value than a small matched-length construction. Conversely, synthetic controls alone can miss correlations among length, content, locality, and labels.

A staged inventory should contain: a small controlled case for each mechanism; a bounded real subset for validation; and larger cases only when the hypothesis requires capacity or scale. Record preparation time and access limitations as part of benchmark feasibility, without confusing them with model execution cost.

## 13. Hardware changes sensitivity to properties

The same property can matter at different stages on different machines. Resource ratios and software support are more explanatory than labels such as laptop or server.

| System characteristic | Property sensitivity to investigate | Necessary control |
|---|---|---|
| Small accelerator memory | Long tails, large cardinality, padded shapes, sparse-format expansion | Peak live state, reserved capacity and admission policy |
| High compute relative to memory bandwidth | Irregular gathers, embedding misses, low-reuse sparse execution | Actual traffic and independent request concurrency |
| Shared CPU/GPU memory | Decode/preprocess traffic competing with model traffic | Concurrent CPU load, placement and shared bandwidth |
| Slow host/device link | Cardinality-driven offload and sampled-feature transfer | Residency and exposed transfer timeline |
| Multi-socket host | Large categorical/graph working sets and producer placement | NUMA affinity and first-touch policy |
| Multi-GPU or multi-node system | Degree/expert skew, partition cuts, length-induced stragglers | Per-rank work and exposed communication |
| NPU or constrained compiled runtime | Shape variability and unsupported sparse/ragged paths | Placement, fallback and recompilation traces |
| Fast local storage with limited CPU | Encoded data may become decode-limited | Codec throughput and cache state |
| Remote or bandwidth-limited storage | Compressibility and sampling order can dominate ingestion | Actual read volume, request granularity and overlap |
| Sustained power-limited device | Heavy preprocessing and model computation may share power | Time-aligned power, clocks, temperature and latency |

These are test directions, not measured rankings. Reuse the operating-state controls from priority 1. A shape tail that causes OOM on one GPU may merely select a slower kernel on another. A skewed trace can fit one cache's hot set and exceed another's. A codec benefit can reverse when transfer or decode throughput changes.

## 14. Experimental method and explanation quality

### 14.1 Build matched contrasts before full benchmark matrices

Start with the [experiment catalogue](experiments.md). Each experiment declares invariants, the intervention, expected mediators, alternative explanations, and a negative or null result that would narrow the claim. Save the actual achieved property profile before and after the transformation.

Use three outcome levels: operator time, phase time, and complete-job/service objective. A property can improve one kernel while adding conversion overhead or changing training progress. Include those costs at the appropriate level rather than hiding them in a single composite score.

Use paired datasets and interleaved/randomized trial order where appropriate. Repeat from fresh processes when compilation or allocator state matters; also preserve warm repeated-use cases when they reflect the intended workload. Record failures, truncation, dropped examples, and out-of-memory points. Excluding them biases the apparent feasible region.

### 14.2 Validate transformations and semantics

For lossless codecs, verify decoded equality. For row/node permutations, invert the transformation and compare outputs within a declared numerical tolerance. For packing, verify attention and loss boundaries, not only matching tensor sizes. For graph rewiring, explicitly label changed task semantics. For resampling categorical values, preserve or deliberately alter label relationships and document which.

Training order and accumulation can change updates even if every example is eventually processed. Report examples, useful and supervised tokens, optimizer steps, effective batch, validation metric, and tuning budget. A faster epoch is not sufficient evidence of faster learning.

### 14.3 Fit size-only and property-aware explanations

Use a baseline model with relevant size coordinates and fixed system conditions. Add property descriptors and a small number of mechanistically motivated interactions. Compare on held-out dataset families or transformations, not only random runs from the same generated family.

Evaluate prediction error, boundary-location error, and residual structure. If residuals change abruptly with a property, inspect kernel selection, capacity, or fallback. A flexible predictor may fit the data without explaining a transition; retain the underlying trace evidence.

Do not demand that all effects be smooth or monotonic. A cardinality sweep can cross a dictionary or memory threshold. A sequence distribution can trigger a new compiled shape. A sparse pattern can become unsuitable for a specialized kernel. Report intervals and implementation conditions rather than one universal threshold.

### 14.4 Grade evidence by what it establishes

Use separate fields for publication status, inspected depth, experimental design, causal strength, and portability. A peer-reviewed end-to-end speedup can be weaker evidence for one isolated property than a narrow controlled permutation experiment. An implementation specification can strongly establish a format rule while offering no evidence of actual runtime improvement.

The current synthesis has strongest direct support for ordering/structure effects, packing-related waste, multi-statistic embedding placement, and representation-dependent pipeline costs. Pure size-matched causal evidence is thinner for some broad labels such as “compressibility” or “domain difficulty,” because many systems papers change several components together. The catalogue should preserve that difference.

## 15. Recommended first benchmark suite and remaining gaps

The first suite should prioritize contrasts that can preserve exact data or exact useful-work budgets:

1. Sequence grouping on the same multiset, then matched-token length distributions and validated packing.
2. Sparse row permutations and equal-nnz structure variants, including preprocessing amortization.
3. Fixed-table categorical traces crossing skew and order, followed by separate capacity-scaled cardinality.
4. Exact graph relabeling, then degree/topology and sampling contrasts.
5. Equal-pixel shape mixtures, with separate fixed-output-size decode tests.
6. Identical decoded payload under lossless codecs and cache-placement alternatives.

After these controls, validate on bounded real-data subsets and only then expand to hardware comparisons. This ordering reduces the risk of attributing a device or runtime difference to a dataset property that was never measured.

Important unresolved questions include transfer of older kernel results to current libraries; reliable low-cost profiling of long tails and reuse; interactions among multiple properties; quality-preserving interventions on graphs and categorical data; and model-conditioned routing effects. These are concrete gaps for later measurements rather than reasons to collect more dataset names indiscriminately.

The resulting catalogue should answer: **which property, measured at which stage, changes which work or resource demand, under which implementation, with what evidence and uncertainty?** A dataset name should locate the evidence, not replace that explanation.
