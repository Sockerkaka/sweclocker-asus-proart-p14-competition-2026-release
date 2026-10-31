# Primary-source ledger

Sources inspected for this synthesis, cutoff 24 October 2026. “Abstract” means bibliographic page and abstract, not a full experimental audit. “Sections” means relevant full-text sections were inspected, not every proof, appendix, artifact, or result. “Documentation” is implementation guidance, not independent experimental validation. Prior-study material was reused where indicated. No cited experiment was independently reproduced here.

Rows distinguish what the source supports from limits on our use of it. The report's benchmark prescriptions and hardware extrapolations are synthesis, not claims that the cited authors tested every suggested failure case.

| ID | Source | Inspection | Supports | Limit |
|---|---|---|---|---|
| S01 | [FlashAttention](https://arxiv.org/abs/2205.14135) | Abstract; mechanism also covered in prior study | IO-aware exact dense attention versus separate sparse extension | Original baseline and hardware generations; not a modern universal speedup |
| S02 | [PyTorch numerical accuracy, 2.14](https://docs.pytorch.org/docs/2.14/notes/numerical_accuracy.html) | Documentation sections | Floating-point nonidentity and conditioning risks | Versioned implementation guidance; no application-specific tolerance |
| S03 | [torch.compile API](https://docs.pytorch.org/docs/stable/generated/torch.compile) | Documentation | Guards, compilation cache and fallback behavior | Stable URL may change; runtime revision must be pinned |
| S04 | [Reducing compile time](https://docs.pytorch.org/docs/main/user_guide/torch_compiler/compile/programming_model.reducing_compile_time.html) | Documentation | Cold-start and shape-driven preparation costs | Main-branch guidance; no measured break-even for this project |
| S05 | [Enhancing Training Efficiency Using Packing with Flash Attention](https://arxiv.org/abs/2407.09105) | Abstract; relevant v2 sections in previous study | Packing implementation and training-control issues | Versions differ; no numerical result transferred here |
| S06 | [PagedAttention](https://arxiv.org/abs/2309.06180) | Abstract | Allocation and KV-sharing mechanism | Original serving-system comparison includes system-level changes |
| S07 | [vLLM automatic prefix caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching.html) | Documentation | Prefix reuse and prefill-specific savings | Latest documentation is mutable; no all-workload guarantee |
| S08 | [Sarathi-Serve](https://arxiv.org/abs/2403.02310) | Abstract | Chunked prefill and latency-constrained capacity | Particular model/hardware/SLO combinations |
| S09 | [DistServe](https://arxiv.org/abs/2401.09670) | Abstract | Phase separation and bandwidth-aware placement | Not evidence that disaggregation helps low load |
| S10 | [PyTorch checkpointing, 2.14](https://docs.pytorch.org/docs/2.14/checkpoint.html) | Documentation, warnings and parameters | Recomputation, RNG and state limitations | Correct usage still needs application-level gradient checks |
| S11 | [ZeRO-Infinity](https://arxiv.org/abs/2104.07857) | Abstract; prior compendium context | GPU/CPU/NVMe state management | Cluster demonstration does not establish laptop throughput |
| S12 | [FFCV](https://arxiv.org/abs/2306.12517) | Abstract; prior study full-text context | Combined input-pipeline optimization | Full-recipe benefit cannot be assigned to one component |
| S13 | [Mixed Precision Training](https://arxiv.org/abs/1710.03740) | Abstract | Master weights and loss-scaling recipe | Not a blanket guarantee for all reduced-precision operations |
| S14 | [Scaling FP8 training to trillion-token LLMs](https://arxiv.org/abs/2409.12517) | Abstract, v2 | Long-horizon stabilization and reported Gaudi2 result | Experimental tables not audited; recipe-specific claim |
| S15 | [Apertus v1 technical report](https://arxiv.org/html/2509.14233v2) | Sections on FP8 and appendix D | Delayed numerical regression and rollback | One late-training recipe; not a verdict on FP8 generally |
| S16 | [GPTQ](https://arxiv.org/abs/2210.17323) | Abstract | Post-training weight quantization and implementation results | Original model/task scope; no guarantee for current workloads |
| S17 | [AWQ](https://arxiv.org/abs/2306.00978) | Abstract, v6 | Activation-informed scaling and packed implementation | Framework gains combine quantization and implementation changes |
| S18 | [SmoothQuant](https://arxiv.org/html/2211.10438v7) | Efficiency sections | Context/decode distinction and quantization overhead contrast | OPT/A100 measurements; cannot transfer their ratios directly |
| S19 | [Exploring the Trade-Offs: Quantization Methods, Task Difficulty, and Model Size](https://arxiv.org/abs/2409.11055) | Abstract, v6; IJCAI 2025 | Wider task-dependent evaluation | Earlier versions have different titles/scope; no universal method ranking |
| S20 | [Does quantization affect models' performance on long-context tasks?](https://arxiv.org/html/2505.20276v3) | Results sections and task breakdowns | Context, language and task sensitivity | Quality study; not a throughput ranking or noninferiority certification |
| S21 | [KIVI](https://arxiv.org/html/2402.02750v2) | Mechanism and efficiency section 4.2.4 | Asymmetric cache quantization and capacity-enabled batching | Throughput experiment changes batch; short average prompt lengths |
| S22 | [The Pitfalls of KV Cache Compression](https://arxiv.org/abs/2510.00231) | Abstract; primary author PDF excerpt; v2 ACL 2026 | Multi-instruction degradation under eviction | Two tested backbones; does not establish every eviction policy fails |
| S23 | [Hold Onto That Thought](https://arxiv.org/abs/2512.12008) | Abstract | Reasoning workload dependence and trace-length effects | Preprint; detailed runtime attribution not audited |
| S24 | [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192) | Abstract and stated guarantee | Exact target-distribution preservation under the algorithm | Implementation compliance must be checked separately |
| S25 | [SPEED-Bench](https://arxiv.org/html/2604.09557v2) | Overview and experimental section 8 | Real-workload, draft-cost and concurrency effects | B200 configurations and selected engines; no universal acceptance threshold |
| S26 | [SparseGPT](https://arxiv.org/abs/2301.00774) | Abstract | Pruning feasibility in evaluated large models | Perplexity and sparsity do not establish end-to-end task equivalence |
| S27 | [PyTorch semi-structured sparse BERT tutorial](https://docs.pytorch.org/tutorials/advanced/semi_structured_sparse.html) | Documentation, setup and result table | Shape-dependent runtime and residual F1 difference | A100-tested tutorial; prose/table rounding differs; no uncertainty estimate |
| S28 | [QLoRA](https://arxiv.org/abs/2305.14314) | Abstract | Memory-efficient quantized-base adaptation | Selected task quality is not full-finetuning equivalence everywhere |
| S29 | [LoRA Learns Less and Forgets Less](https://arxiv.org/abs/2405.09673) | Abstract, v2; TMLR 2024 | Learning/retention tradeoffs | Tested adaptation domains and ranks; not all adapters |
| S30 | [Latent Consistency Models](https://arxiv.org/abs/2310.04378) | Abstract | Few-step distilled image generation and preparation cost | Not distributional equivalence to the teacher |
| S31 | [Faiss index documentation](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes) | Documentation overview | Exhaustive versus approximate/compressed index choices | Index quality does not determine downstream answer quality alone |
| S32 | [Billion-scale similarity search with GPUs](https://arxiv.org/abs/1702.08734) | Abstract | Exact and approximate GPU search implementation | Historical hardware/baseline; no modern hardware speed ranking here |
| S33 | [Cluster-GCN](https://arxiv.org/abs/1905.07953) | Abstract | Graph-cluster training mechanism | Sampling changes training; full-graph equivalence not established |
| S34 | [GPyTorch BBMM](https://arxiv.org/abs/1809.11165) | Abstract; prior-study context | Iterative matrix operations and preconditioning | Model exactness differs from finite numerical accuracy |
| S35 | [XGBoost tree methods](https://xgboost.readthedocs.io/en/stable/treemethod.html) | Documentation, 3.4.2 | Exact, approximate and histogram split methods | Split-search accuracy is not held-out generalization |
| S36 | [MLPerf inference submission guidelines](https://github.com/mlcommons/inference/blob/master/Submission_Guidelines.md) | Official guidelines | Separate quality/performance qualification | Mutable rules; benchmark-specific relative targets |
| S37 | [MLCommons AlgoPerf](https://mlcommons.org/benchmarks/algorithms/) | Official benchmark description | Time-to-target and nonattainment accounting | Ruleset-specific comparison; not a universal optimizer ranking |
| S38 | [Towards Easier-to-Tune Training Algorithms](https://arxiv.org/abs/2610.13036) | Abstract, 9 October 2026 preprint | Steps versus wall time under fixed-system benchmark | Recent self-tuning results; full experiment audit remains outstanding |

## Search and selection method

The search followed the requested mechanisms: exact execution changes; memory and cache management; precision/quantization; speculation; sparsity; adaptation; numerical and classical ML approximations. For prominent positive demonstrations, additional queries sought counterexamples or broader evaluations, especially long-context quantization, sustained FP8 training, sparse-kernel shapes, and speculation concurrency.

Primary papers, author-hosted materials, official framework documentation, and official benchmark rules were retained. Secondary summaries helped locate papers but do not support the report's technical claims. Versions were checked when arXiv redirected to a later revision; the 2025 quantization paper's updated title is used here.

This is purposive coverage, not a reproducible exhaustive systematic-review search. It has no completeness claim, no meta-analysis, and no pooled speedup estimate. Search engines, open-access availability, and the prominence of LLM work can bias coverage. Abstract-only sources support narrower claims than inspected experiment sections. Positive and negative findings may involve different models and implementations; they explain conditionality rather than constituting direct replications.

## Evidence extraction rules for future additions

Capture exact source version, model/checkpoint, dataset revision, tasks, quality metric and margin, comparator, numerical format, hardware, batch/load, lifecycle boundary, and uncertainty. Distinguish reported numbers from values calculated from a source table. Store “not inspected” rather than reconstructing missing details from a paper title or another implementation.

Require an adverse case or an explicit unresolved regression question for each new optimization. A source stating “negligible degradation” must be translated into its actual metric and test scope before a local candidate is admitted. If a source changes, preserve the original extraction and add a revised record rather than silently overwriting the historical claim.
