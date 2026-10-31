# Dataset properties research proposal

Date: 24 October 2026. Priority 2 in the ML resource catalogue.

Follow-up: the subsequent [dataset-properties research package](dataset-properties-2026-10-24/README.md) implements this proposal as a literature synthesis and benchmark design catalogue. This proposal remains the planning record; hardware experiments remain unexecuted.

## Purpose and research question

**Which dataset properties cause performance changes beyond those explained by dataset size, and through which mechanisms?**

The intended result is an explanatory taxonomy: properties connect to computational work, memory access, execution shape, scheduling, and learning difficulty, which in turn connect to measured performance. Dataset names will serve as examples and validation cases, rather than as the taxonomy itself.

This proposal defines the next research deep dive. It does not conduct the new literature review, establish empirical findings, select final benchmark datasets, or authorize benchmark execution. The initial hypotheses below are questions to investigate.

The previous [bottleneck-transitions report](bottleneck-transitions-2026-10-23/report.md) and [transition atlas](bottleneck-transitions-2026-10-23/transition-atlas.md) supply the systems framework. This study adds the input properties that may move those boundaries.

## Research objectives

1. Define measurable properties independently of particular dataset brands or model checkpoints.
2. Separate effects of total work from effects of distribution, structure, ordering, and representation.
3. Identify which effects depend on model family, algorithm, runtime, or hardware.
4. Find controlled experiments and counterexamples in primary literature.
5. Design matched datasets and transformations that can test the proposed mechanisms.
6. Produce property-based benchmark profiles and evidence records that integrate with priority 1.

The research should distinguish **execution efficiency** at fixed work and quality, **changes in required work**, and **changes in time to target quality**. All are relevant, but they answer different questions.

## What independent of dataset size will mean

There is no single sufficient scalar called dataset size. Every comparison should declare a size vector where applicable:

`records, logical elements, useful tokens, padded tokens, nonzeros, nodes, edges, decoded pixels or voxels, uncompressed bytes, encoded bytes`.

Also record feature dimension and representation precision. Some quantities are necessarily coupled: changing density at fixed matrix dimensions changes nonzero count; changing mean resolution at fixed image count changes pixels. Such experiments should identify the changing work explicitly instead of claiming complete independence from size.

We will use three comparison types:

| Comparison | Fixed quantities | What it can establish |
|---|---|---|
| Matched logical workload | Task, records and relevant dimensions | Total effect of a property, including changes in work or representation |
| Matched useful work | Relevant token, nonzero, edge, or pixel budget | Efficiency effects of distribution, structure, ordering, and batching |
| Matched transferred or stored bytes | Byte budget and declared encoding | Effects beyond transfer volume, while identifying any changed logical work |

The strongest claim of an effect beyond size requires a controlled or convincingly matched comparison. Regression that adjusts for size is useful supporting evidence, but does not by itself establish causality.

A common causal structure will guide extraction:

`property → work or access pattern → executed kernels and scheduling → resource demand → performance`.

Model, algorithm, encoding, cache state, hardware, and operating conditions can modify those relationships. Padding, cache hits, and encoded byte size may be **mediators** of a property effect; controlling them away estimates a different effect. Each study should say whether it measures the total effect or isolates one mechanism.

## Initial taxonomy to investigate

The following categories are a starting ontology. Their definitions and indicators must be refined against the literature. Mechanisms are hypotheses to test, not conclusions of this proposal.

| Property family | Subproperties and candidate descriptors | Main mechanisms to investigate | Useful matched comparison |
|---|---|---|---|
| Sparsity | Density; structural versus numerical zeros; block size; row/column nonzero distributions; sparsity-pattern stability | Sparse dispatch, indexing overhead, load balance, vectorization, memory traffic | Same dimensions and nonzero count, different spatial pattern or row imbalance |
| Skew | Frequency concentration; hot-set fraction; quantiles; entropy; fitted distribution with goodness-of-fit | Cache reuse, partition imbalance, contention, long-tail service | Same records and cardinality, different frequency distributions |
| Cardinality | Distinct values or IDs; joint cardinality; rare-value fraction; uniqueness ratio | Embedding footprint, dictionary encoding, categorical processing, working-set residency | Same row count and feature schema, different unique-ID counts; report changed table bytes |
| Sequence lengths | Full distribution; mean and upper quantiles; maximum; coefficient of variation; input/output correlation | Padding, packing, attention work, live state, batching and stragglers | Same number of sequences and total useful tokens, different length distributions |
| Graph degree and structure | In/out-degree distributions; hubs; clustering; communities; assortativity; neighbor overlap | Sampling expansion, aggregation imbalance, locality, partition cuts | Same nodes and edges, different degree/topology; degree-preserving variants for topology isolation |
| Image and volume geometry | Height/width/depth; aspect ratios; resolution distribution; patch/token counts; video duration | Padding, activation/workspace size, attention shape, batching and kernel choice | Same image count and decoded-pixel budget, different shapes/distributions |
| Compressibility | Lossless compression ratio; codec throughput; entropy estimate; redundancy; block/window sensitivity | Storage/network transfer versus decoding, memory representation, preprocessing | Same decoded values in different encodings; separately, matched-shape content with different redundancy |
| Ordering and locality | Reuse distance; run lengths; temporal correlation; batch overlap; partition locality | Cache behavior, data loading, shared prefixes, deduplication | Same exact records, different order or grouping |
| Dimensionality and layout | Feature width; dense/sparse mix; tensor strides; contiguity; channel/layout choice | Vectorization, arithmetic intensity, materialization, workspace | Same logical values and shape, different valid physical layout |
| Numerical and statistical difficulty | Conditioning; dynamic range; label noise; imbalance; separability; missingness | Iterations to tolerance, convergence, branching, preprocessing | Fixed dimensions with controlled difficulty; compare matched error or quality |

The seven requested families are mandatory. The three additional families prevent effects from being incorrectly attributed to them. Missingness must not automatically be equated with numerical zero; redundancy must not automatically be equated with low learning difficulty.

## Research questions and proposed experiments by family

### Sparsity

Investigate when sparsity changes executed work, when implementations still process dense tensors, and when metadata or irregularity offsets arithmetic savings. Distinguish unstructured, block, row, and hardware-supported patterns. Separate input sparsity from parameter sparsity and activation sparsity; the latter two are outside the main dataset taxonomy except where inputs demonstrably influence them.

Proposed contrasts: fixed nonzero count with balanced versus concentrated rows; random versus block patterns; stable versus changing patterns across batches. Record index width, sparse format, conversion cost, actual kernels, and numerical equivalence. Investigate performance both including and excluding reusable preprocessing.

### Skew and cardinality

Study these jointly but measure them separately. Cardinality controls the possible key space; skew describes how accesses occupy it. Ordering then determines temporal locality. A large universe with a small hot set is different from uniform accesses to the same universe.

Proposed factorial contrasts: low/high cardinality × low/high concentration × shuffled/clustered order. Hold request count, lookup width, and pooling length fixed. Inspect cache behavior, per-shard traffic, collisions/contention, and tail latency. For categorical learning, separate systems effects from changes in statistical difficulty and model quality.

### Sequence lengths

Investigate whether length variance and tail behavior matter after fixing total useful tokens. Record tokenizer/version, truncation, padding side, masks, packing, prefix sharing, and scheduling. Keep prompt and generated lengths separate, and measure their joint distribution rather than only independent averages.

Proposed contrasts: uniform versus heavy-tailed lengths with matched sequence count and token budget; shuffled versus length-grouped batches; packed versus padded execution. For attention, fixed total tokens does not fix interaction work: record the relevant sum of squared lengths or actual masked attention work. Separate extra arithmetic from utilization losses. Externally fixed output lengths can diagnose systems behavior but are not equivalent to natural model stopping.

### Graph degree and topology

Investigate how degree variance, hubs, communities, and neighbor overlap influence sampling, feature gathering, aggregation, and communication. Node/edge counts alone are insufficient controls for topology questions.

Proposed contrasts: equal node/edge counts with different degree distributions, followed by degree-preserving rewiring to investigate topology beyond degree. Preserve directedness and simple-graph constraints where required. Record sampled unique nodes, repeated neighbors, feature width, partition cuts, and subgraph size. Rewiring can alter labels and task meaning, so distinguish diagnostic graph workloads from quality-preserving learning comparisons.

### Image resolution and geometry

Investigate fixed-resolution pipelines separately from variable-resolution pipelines. If every input is resized identically before model execution, original resolution may affect decode/preprocessing without changing model tensor shape. That distinction is essential.

Proposed contrasts: equal total decoded pixels with different aspect ratios or batch mixtures; fixed final tensors with different source encodings/resolutions; fixed spatial size with different frame-count distributions for video. Record padded pixels, crop policy, patch size, attention pattern, decode time, and kernel choices. Resizing changes visual information and can change quality; synthetic tensors isolate shape effects but do not replace real-image validation.

### Compressibility

Separate content redundancy, encoding choice, and model quantization. A lossless codec changes representation; lossy encoding changes the data; weight quantization is primarily a model/runtime variable.

Proposed contrasts: identical decoded content encoded with different supported lossless formats/settings; matched-size synthetic content with controlled redundancy; compressed versus decoded caches. Measure encoded and decoded bytes, decoder CPU time, transfer time, and accelerator starvation. Determine whether throughput gains come from fewer bytes or a different decoder path. Compression ratio alone is not a predictor of end-to-end speed.

### Statistical difficulty and temporal locality

Treat these as mandatory controls and secondary research modules. For iterative solvers and learning workloads, condition number, noise, imbalance, and optimization settings may change the amount of work needed. For inference, record ordering can change cache reuse without changing the multiset of data.

Proposed contrasts: permutation-only experiments for locality; controlled numerical conditioning at fixed shape for solvers; matched-quality training comparisons with tuning budgets and seed variation. Avoid mixing a faster fixed-step run with a faster time-to-quality result.

## Literature review strategy for the later deep dive

Use primary experimental papers, official benchmark specifications, dataset documentation, and implementation documentation. Surveys can identify terminology and sources but should not substitute for original methods when extracting quantitative claims.

Search by **property × mechanism × workload**, not just dataset names. Initial query groups:

- Sparse matrix structure, nonzero imbalance, block sparsity, indexing overhead, sparse kernel crossover.
- Embedding cardinality, popularity skew, hot-set caching, reuse distance, partition imbalance.
- Sequence-length distribution, padding waste, packing, variable-length attention, serving tails.
- Graph degree skew, neighbor overlap, sampling expansion, partition locality, aggregation imbalance.
- Variable image resolution, aspect-ratio bucketing, patch counts, image decoding, video batching.
- Dataset compression, entropy, decompression throughput, compressed caches, input starvation.
- Condition number, solver convergence, label noise, critical batch, time to accuracy.

Search foundational work for mechanisms and recent work for current runtimes and accelerators. Record the actual search date and cutoff when research resumes. Follow citations to original experiments and look deliberately for negative results or cases where an optimization has no benefit.

Extract each claim into a common evidence record: bibliographic identity/version; inspected sections; property definition; intervention; fixed size vector; uncontrolled differences; model/runtime/hardware; quality criterion; phase timings; uncertainty; result; proposed mechanism; limitations; and replication artifacts.

Classify evidence as: controlled intervention, matched comparison, observational association, analytical prediction, or implementation documentation. Keep publication status and inspection depth as separate fields. Do not infer causality from a paper's vocabulary alone.

For each mandatory family, seek a mechanism study, an end-to-end study, and a contrasting regime or implementation. If any is unavailable after the documented search, mark the gap rather than filling a quota with weak evidence. Deduplicate preprints and proceedings versions.

## Dataset and transformation selection strategy

Use three complementary layers:

1. **Controlled generators:** vary one property while enforcing declared constraints. Validate achieved properties rather than trusting generator parameters.
2. **Matched real-data subsets or transformations:** preserve realism and track what changes. Use multiple selections/seeds to avoid a single convenient sample.
3. **Unmodified real datasets:** test whether the proposed property explanation predicts behavior outside the controlled setting.

Candidate pools to investigate later include sparse matrices, categorical/recommendation tables, tokenized text, graph benchmarks, variable-resolution image collections, and compressed columnar/image/text datasets. Specific names are not selected now. Eligibility will depend on licensing, availability, property coverage, preparation cost, reproducibility, and whether the data permit meaningful matched contrasts.

Every transformation needs a contract: preserved quantities; intentionally changed quantities; incidental changes; semantics/quality implications; measured before/after descriptors; seed; code/version; and validation. Transformations that change meaning remain useful as diagnostics, but must not be presented as equivalent task datasets.

A minimum dataset profile should include distributions and cross-property relationships. Mean sequence length, mean degree, or average compression ratio alone may conceal the tail or partition imbalance of interest. Exact statistics versus sampled estimates, estimator error, and sampling procedure should be recorded.

## Benchmark design and links to priority 1

The later research should produce experiments, not execute them automatically. Start with low-cost profiling and controlled microbenchmarks before recommending full model runs. Examine both isolated stages and the complete pipeline.

| Property module | Related transition protocols | Main explanatory outcome |
|---|---|---|
| Sparsity and layout | BT-02, BT-04, BT-05, BT-32 | Arithmetic savings versus indexing, imbalance, or unsupported execution |
| Skew, cardinality and locality | BT-03, BT-04, BT-24, BT-27, BT-31 | Cache/residency, random-access and partition effects |
| Sequence distributions | BT-06 through BT-09, BT-14, BT-15, BT-18 | Traffic, padding, live state, scheduling and service limits |
| Graph degree and topology | BT-04, BT-22, BT-26 | Sampling expansion, locality and producer/consumer balance |
| Resolution and geometry | BT-05, BT-22, BT-28, BT-29 | Work, workspace, shape efficiency and fixed-stage costs |
| Compressibility | BT-16, BT-17, BT-22, BT-23 | Transfer/decode/cache tradeoffs and amortization |
| Numerical/statistical difficulty | BT-21, BT-25 | Required iterations and time to quality |

These links identify candidate mechanisms, not established causal relationships.

A compact initial design should vary one property at several levels, then test the most plausible interactions. Prioritize sparsity × pattern, cardinality × skew × order, length variance × batching, degree skew × fanout, resolution distribution × padding, and compressibility × storage/decode speed. Avoid an exhaustive Cartesian product before screening influential axes.

Fix software and device configuration for initial comparisons. Then test transfer to a contrasting memory hierarchy or runtime. Record cold versus warm cache, compilation, data placement, power/thermal state, run order, and preprocessing inclusion. Use paired or interleaved trials where suitable and independent repeats for uncertainty.

Report latency, useful throughput, tail behavior, memory, traffic, and required work together. Normalize by useful tokens/pixels/edges/nonzeros as appropriate, but retain absolute timings: normalization can hide a capacity or latency failure. For training and iterative methods, also report work and elapsed time to a common quality/tolerance target.

The explanatory test is whether property descriptors improve predictions over a size-only baseline on held-out datasets or transformations. Split validation by dataset family, not randomly by nearly identical transformed rows. Compare prediction errors, boundary-location errors, and residual patterns. Prediction improvement supports usefulness; controlled interventions remain necessary for causal claims.

## Staged research execution

| Stage | Work | Exit condition |
|---|---|---|
| 1. Definitions and scope | Finalize size vector, property definitions, metrics and causal questions | Every mandatory property has a measurable definition and a valid comparison type |
| 2. Evidence collection | Run targeted searches and extract primary evidence | Every family has an evidence map or a documented search gap |
| 3. Mechanism synthesis | Connect properties to work, access patterns and priority-1 transitions | Conditional explanations distinguish support, inference and uncertainty |
| 4. Dataset and transformation design | Select candidate datasets/generators and define contracts | Each candidate adds property coverage and has a reproducible profiling path |
| 5. Experiment specification | Define matched contrasts, interventions, metrics and feasibility checks | Designs identify confounders, quality criteria and expected falsification outcomes |
| 6. Catalogue integration | Produce taxonomy, schemas, evidence ledger and prioritized benchmark designs | Artifacts cross-reference and can support a later implementation phase |

Complete stages in order, allowing evidence to revise definitions. At limited budget, finish a coherent module before expanding the source count. Save the evidence table and unresolved questions after each family so the work can resume without repeating searches.

A proposed allocation of research effort is 15% definitions, 35% evidence collection, 20% synthesis, 20% dataset/experiment design, and 10% integration/review. These are planning proportions, not a token budget or time estimate.

## Concrete deliverables and acceptance criteria

The later deep dive should produce:

- **Property taxonomy:** definitions, descriptors, units, distribution summaries, applicable families, dependencies and measurement caveats.
- **Mechanism matrix:** property → work/access change → potential bottleneck → diagnostic evidence → competing explanation.
- **Evidence ledger:** primary sources, inspected methods, fixed/changing quantities, confidence and portability limits.
- **Dataset-property inventory:** candidate datasets characterized by properties, with unknown fields marked explicitly.
- **Transformation catalogue:** reproducible contracts for controlled or matched comparisons.
- **Experiment catalogue:** prioritized designs linked to the priority-1 transition IDs.
- **Machine-readable schemas:** property profiles, evidence records and experiment definitions, with an example populated only from verified information.
- **Synthesis report:** what is supported, what remains conditional, and which experiments most reduce uncertainty.

Completion requires coverage of all seven requested property families; explicit size controls; separation of data, representation and execution-policy effects; quality safeguards; and at least one falsifiable experiment design per family. Interaction designs must explain why their chosen variables belong together. Unsupported claims remain hypotheses, and missing evidence remains visible.

The first recommended module is **sequence-length distribution and batching**, because it directly extends the existing batch/context transition framework. Follow with **cardinality, skew and locality**, then **sparsity and graph structure**, then **image geometry and compressibility**. This order is for research continuity, not a claim that one property matters most across all ML.

## Handoff for the next research session

Use this proposal and the priority-1 report as starting context. Conduct the priority-2 literature review and synthesis, focusing on dataset properties beyond size. Refine the taxonomy using primary evidence, preserve fixed/changing quantities in every extracted experiment, and develop the listed deliverables. Begin with sequence lengths and batching; then cover all mandatory families. Do not download large datasets, run hardware benchmarks, or treat proposed hypotheses as established results. End with a prioritized set of executable benchmark designs and clearly marked evidence gaps.
