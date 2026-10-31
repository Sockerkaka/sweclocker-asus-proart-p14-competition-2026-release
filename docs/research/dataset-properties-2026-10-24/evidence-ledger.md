# Evidence ledger

Cutoff: 24 October 2026. Targeted searches covered each mandatory property family, then followed primary methods and implementation documentation. This is a scoping synthesis, not an exhaustive systematic review. Search results after the cutoff, secondary summaries, and unrelated model-weight compression studies were not used as primary evidence for dataset-property claims.

Evidence classes: **controlled** means an intervention preserves important workload quantities; **system** means a systems evaluation with multiple changing components; **characterization** describes observed workload properties; **documentation** establishes formats/capabilities; **dataset** establishes provenance and metadata. These labels do not imply that experiments were reproduced. No hardware experiments or dataset profiling were performed here.

## S01 — Efficient Sequence Packing without Cross-contamination

[Inspected 2022 revision](https://arxiv.org/html/2107.02027v2). **Controlled/system.** Inspected packing methods, IPU results, and training/optimizer discussion. Supports padding removal and the need to preserve sequence boundaries and effective batch. Cycle-based throughput calculations and training outcomes are distinct evidence. Hardware, compiler behavior, accumulation, and optimizer adjustments constrain portability.

## S02 — Enhancing Training Efficiency Using Packing with Flash Attention

[2024 preprint, revision 2](https://arxiv.org/html/2407.09105v2). **Controlled/system.** Inspected setup, tables, and batch-size/sample-selection ablations. Eight A100-80GB GPUs with FSDP; selected 20K-example subsets. Useful paired padding/packing comparisons, but maximal packing changes updates and losses. Different datasets are not pure length-only interventions. Current runtime boundary support must be rechecked.

## S03 — Prepacking

[2024 preprint](https://arxiv.org/abs/2404.09529). **System; abstract inspected.** Targets variable-length prompt prefill against a padding-based Hugging Face baseline. Supports an inference application of packing. Does not establish a gain against every modern variable-length serving engine; full reproduction would require its exact request distribution and baseline.

## S04 — Transformers padding-free training

[Current main documentation](https://huggingface.co/docs/transformers/main/padding_free). **Documentation.** Inspected boundary preparation and architecture-specific caveats. Shows that boundary metadata requirements depend on model/runtime. Main is mutable and may require source installation; freeze a commit or corresponding release before implementation. This is not performance evidence.

## S05 — Learning Sparse Matrix Row Permutations for Efficient SpMM

[ISPASS 2021 manuscript](https://d1qx31qr3h6wln.cloudfront.net/publications/ISPASS_2021_Sparse_Row_Permutations.pdf). **Controlled/characterization.** Inspected permutation methods, corpus selection, hardware, and results. Particularly relevant because ordering changes while dimensions and entries remain fixed. Best-permutation results are oracle-selected; conversion amortization and historical kernels limit transfer. SuiteSparse selection is not representative of every ML sparse workload.

## S06 — XGBoost GPU memory documentation

[Documentation resolving to 3.4.2 when inspected](https://xgboost.readthedocs.io/en/stable/gpu/). **Documentation.** Inspected compressed ELLPACK and histogram-memory discussion. Supports maximum-versus-average row length as a representation concern. Actual allocations depend on quantization and workspace; no universal numerical speedup follows from the format description.

## S07 — RSH-SpMM

[2026 preprint](https://arxiv.org/abs/2603.08734). **System; abstract inspected.** Describes adaptive row partitioning, dense fragments, and irregular-row paths. Included as recent evidence that structural specialization remains active research. Detailed numerical claims are not promoted to benchmark expectations without methods review and replication.

## S08 — RecShard

[ASPLOS 2022 paper](https://cs.stanford.edu/people/trippel/pubs/RecShard-Sethi-ASPLOS-22.pdf). **Characterization/system with ablations.** Inspected feature statistics, hashing, setup, and ablations. A100-40GB and host-memory setting; embedding sections are profiled separately. Supports frequency, pooling, coverage, and placement jointly. Whole-model benefits are partly analytical projections and should not be confused with directly measured embedding performance.

## S09 — Herald

[NSDI 2024 publication page](https://www.usenix.org/conference/nsdi24/presentation/zeng). **System; official abstract inspected.** Access-aware embedding scheduling reduces transmissions in the reported distributed setup. This supports scheduling as a mechanism, not an isolated causal estimate of popularity skew. A full replication needs communication, update, and allocation details from the paper.

## S10 — Parquet encoding specification

[Official specification](https://parquet.apache.org/docs/file-format/data-pages/encodings/). **Documentation.** Inspected dictionary fallback and encoding descriptions. Establishes how cardinality and ordering can interact with representations. Writer policy, page size, implementation support, and codec settings determine actual behavior. A format rule is not a runtime benchmark.

## S11 — GNNAdvisor

[2021 paper revision](https://arxiv.org/html/2006.06608v3). **System with component analysis.** Inspected community-aware renumbering, model settings, and evaluation context. Supports graph/order-dependent locality and adaptive execution. Whole-system comparisons bundle workload management and memory optimizations; separate the reordering contribution and its preprocessing cost.

## S12 — NetworkX double-edge swap

[Official implementation documentation](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.swap.double_edge_swap.html). **Documentation.** Degree preservation is the transformation's stated purpose. Does not establish preservation of labels, connectivity, or unbiased sampling over a desired graph ensemble. Validate these properties before interpreting generated workloads.

## S13 — NaViT

[Inspected initial 2023 report](https://arxiv.org/html/2307.06304v1). **System/algorithm.** Inspected shape packing, masked attention, sampling, and compute-matched evaluation discussion. Provides evidence for flexible geometry processing. Multiple model/training changes prevent assigning total improvement to aspect ratio alone. Large-scale training datasets also limit direct small-dataset replication.

## S14 — FFCV

[2023 paper](https://arxiv.org/html/2306.12517v1). **System.** Inspected compression choices, memory-constrained cases, and concurrent loading. Strong evidence that representation, CPU preparation, and caching interact. The total pipeline improvement is not a compression-only treatment; resizing and training configurations must remain visible.

## S15 — Seneca

[FAST 2026 paper](https://www.usenix.org/system/files/fast26-desai.pdf). **System with sensitivity analysis.** Inspected cache-form choices, hardware/dataset setup, and cold/warm evaluation. Encoded, decoded, and augmented caches have different capacities and saved work. Sampling policy and cache partitioning change together in the full system, and accuracy agreement is empirical rather than an equivalence proof.

## S16 — nvCOMP

[Official documentation](https://docs.nvidia.com/cuda/nvcomp/). **Documentation.** Lists GPU lossless compression/decompression options. Supplies implementation candidates for experiments; does not establish superiority over CPU decoding or uncompressed transfer. Codec settings, device support, resource contention, and complete-pipeline timing remain necessary.

## S17 — Scaling Multi-Node MoE Inference Using Expert Activation Patterns

[April 2026 preprint](https://arxiv.org/abs/2604.23150). **Characterization/system; abstract inspected.** Reports domain-dependent activation patterns and grouping/placement approaches. Supports model-conditioned routing profiles. The abstract's communication-reduction figure is malformed in the retrieved text, so no numerical claim is repeated here. Domain comparisons require length and policy controls.

## S18 — Local routing consistency of MoE models

[Record revised February 2026](https://arxiv.org/abs/2505.16056). **Characterization; abstract inspected.** Distinguishes local routing consistency, cache potential, and load balance across models. Supports recording local and global statistics separately. Results are model-dependent and do not make routing an intrinsic dataset-only attribute.

## S19 — GPyTorch and BBMM

[NeurIPS 2018 paper record](https://arxiv.org/abs/1809.11165). **Algorithm/system; abstract and framing inspected.** Preconditioning and iterative computation motivate recording tolerance and convergence work. The report does not infer a universal iteration count or runtime from matrix size alone. Detailed conditioning experiments would be a follow-up.

## S20 — SuiteSparse Matrix Collection

[Official collection](https://sparse.tamu.edu/). **Dataset metadata/access status.** Inspected filters and current availability alert. Suitable metadata for selecting sparse structures, but matrix downloads were reported unavailable at inspection. Future acquisition must recheck access and cache downloads responsibly; no matrices were obtained here.

## S21 — Open Graph Benchmark node datasets

[Official dataset documentation](https://ogb.stanford.edu/docs/nodeprop/). **Dataset.** Inspected count conventions, features, splits, and graph descriptions. Logical versus bidirectional stored edges require explicit handling. Dataset documentation does not supply all degree/locality statistics needed for this catalogue; selected revisions must be profiled.

## S22 — Criteo click logs

[Official release documentation](https://ailab.criteo.com/download-criteo-1tb-click-logs-dataset/). **Dataset.** Inspected schema, chronology, hashing, missingness, and release differences. Sampling and hashed identifiers constrain interpretations of real-world frequency and cardinality. Do not treat the Kaggle and larger releases as interchangeable subsets.

## S23 — Open Images

[Official V7 index](https://storage.googleapis.com/openimages/web/index.html). **Dataset.** Confirms release and annotation families. No geometry histogram was measured; candidate status does not imply a validated shape distribution or acquisition manifest. Use the selected image list and task-specific annotations as distinct versioned inputs.

## S24 — OrcaMath dataset

[Publisher dataset card](https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k). **Dataset.** Inspected fields and release metadata. Suitable for question/answer profiling; visible string-length summaries are not tokenizer lengths. A fixed tokenizer, template, revision, and subset are required before use in matched experiments.

## S25 — FLAN

[Official repository](https://github.com/google-research/FLAN). **Dataset construction source.** Provides the task/mixture context for candidate selection. This study did not reconstruct a mixture or verify the exact 20K subsets used by another paper. Preserve that gap rather than labeling arbitrary FLAN-derived data a replication.

## What remains weaker than the headline question

The literature offers convincing mechanisms and several useful controlled interventions, but not a universal set of size-matched causal coefficients. Data-loading studies often modify storage, caching, and scheduling together. Variable-resolution studies can change information content and architecture. Real categorical datasets confound cardinality, skew, missingness, and labels. Routing evidence inspected here is preliminary at the methods level.

The experiment catalogue addresses these gaps with matched invariants and explicit falsification conditions. Promotion from a hypothesis to a catalogue finding should require measured property profiles, phase attribution, and a reproducible comparison—not merely a published end-to-end speedup.
