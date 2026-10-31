# Evidence ledger

Research conducted 24–25 October 2026. The package directory retains its start date. Sources below are primary research, official documentation, dataset-owner material or original project repositories. This is a targeted synthesis, not an exhaustive systematic review.

“Abstract” limits use to the abstract's claims. “Sections” means the relevant source text was inspected, not every linked document. Indexed material was used where indicated. Latest/stable/main references must become pinned versions or commits in a benchmark release.

| ID | Source | Type | Inspection | Contribution and limit |
|---|---|---|---|---|
| S01 | [Fathom](https://arxiv.org/abs/1608.06581) | Research paper | Abstract | Archetypal workload diversity; historical models do not define current completeness |
| S02 | [AIBench Training](https://arxiv.org/html/2004.14690v4) | Research paper | Full-text subset-selection and cost sections | Different ranking/characterization subsets; reported savings apply to its experiment |
| S03 | [FAMBench](https://github.com/facebookresearch/FAMBench) | Original project | Indexed README | Model/implementation/mode/configuration structure; no universal smallest suite |
| S04 | [DeepBench](https://github.com/baidu-research/DeepBench) | Original project | README sections | Operation probes; not complete application or quality evaluation |
| S05 | [MLPerf Inference paper](https://arxiv.org/abs/1911.02549) | Research paper | Abstract and indexed paper sections | Scenario, quality and comparability rationale; historical results not reused as current numbers |
| S06 | [MLPerf Inference v6.1 announcement](https://mlcommons.org/2026/09/mlperf-inference-v6-1-results/) | Benchmark organization | Indexed announcement | New RAG/agentic scenarios; does not prescribe this core |
| S07 | [MLPerf Inference reference suite](https://github.com/mlcommons/inference) | Benchmark implementation | Version/model-list sections | Current workload examples; old explanatory pages can differ |
| S08 | [DAWNBench](https://dawn.cs.stanford.edu/publications/dawnbench/dawnbench-end-end-deep-learning-benchmark-and-competition) | Author publication page | Abstract | Time-to-quality motivation; short-step speed is insufficient |
| S09 | [AlgoPerf](https://mlcommons.org/benchmarks/algorithms/) | Benchmark organization | Indexed methodology/results description | Training-target and tuning distinction; same-system algorithm comparison |
| S10 | [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) | Model-owner card | Card sections | Candidate small decoder and supported context; no local qualification |
| S11 | [CIFAR datasets](https://www.cs.toronto.edu/~kriz/cifar.html) | Dataset-owner documentation | Indexed dataset description | Compact natural image anchor; native images are small |
| S12 | [Torchvision ResNet-18](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.resnet18.html) | Official library documentation | Model page | Architecture/reference route; proposed CIFAR adaptation is distinct |
| S13 | [DLRM](https://arxiv.org/abs/1906.00091) | Research paper | Abstract | Categorical embeddings and dense interaction motivation; synthetic fixture is our proposal |
| S14 | [Criteo datasets](https://ailab.criteo.com/ressources/) | Dataset-owner page | Indexed dataset list | Optional natural recommendation data; terms and preparation require pinning |
| S15 | [GNNMark](https://people.bu.edu/joshi/files/gnnmark-ispass-2021.pdf) | Author-hosted research paper | Abstract and indexed introductory sections | Graph diversity and execution characterization; not all graphs represented by core |
| S16 | [Open Graph Benchmark node tasks](https://ogb.stanford.edu/docs/nodeprop/) | Dataset/benchmark documentation | Dataset and split sections | Natural graph anchor and semantics; synthetic rewiring is a different task |
| S17 | [XGBoost GPU support](https://xgboost.readthedocs.io/en/stable/gpu/index.html) | Official documentation | Memory and execution sections | Histogram and storage mechanisms; support is version-specific |
| S18 | [UCI Adult](https://archive.ics.uci.edu/dataset/2/adult) | Dataset-owner documentation | Dataset page | Small mixed-type task anchor; not a memory-scale stress dataset |
| S19 | [Latent diffusion models](https://arxiv.org/abs/2112.10752) | Research paper | Abstract | Iterative denoising and latent pipeline motivation; no universal performance extrapolation |
| S20 | [MegaBlocks](https://arxiv.org/abs/2211.15841) | Research paper | Abstract | Routing/padding/token-dropping distinction; no speedup imported into proposed suite |
| S21 | [NCCL Tests](https://github.com/NVIDIA/nccl-tests) | Original project | Indexed usage and measurement sections | Collective-probe route; application scaling requires separate tests |
| S22 | [DLIO](https://github.com/argonne-lcf/dlio_benchmark) | Original project | Indexed README and current documentation description | Configurable I/O emulation; inspect release-specific capabilities |
| S23 | [MLPerf Storage](https://github.com/mlcommons/storage) | Benchmark implementation | Repository overview | Dedicated storage scope; not an application-quality benchmark |
| S24 | [ANN-Benchmarks](https://github.com/erikbern/ann-benchmarks) | Original project | Repository and indexed result dimensions | Recall/performance and index costs; RAG quality requires further evaluation |
| S25 | [WikiText](https://huggingface.co/datasets/Salesforce/wikitext) | Dataset-owner card | Dataset card | Text split and preprocessing choices; language-modeling quality is not general assistant quality |
| S26 | [Mamba](https://arxiv.org/abs/2312.00752) | Research paper | Abstract | Alternative state-space execution; does not substantiate diffusion-text claims |
| S27 | [PyTorch distributed communication](https://docs.pytorch.org/docs/2.14/distributed.html) | Official documentation | API overview | Candidate communication route; exact backend/topology support must be checked |
| S28 | [Speculative decoding](https://arxiv.org/abs/2211.17192) | Research paper | Abstract | Draft/verification and distribution-preserving algorithm; implementation conditions matter |
| S29 | [GPyTorch inference](https://arxiv.org/abs/1809.11165) | Research paper | Abstract | Iterative matrix-based GP route; solver convergence remains part of experiment |
| S30 | [Whisper](https://github.com/openai/whisper) | Original model project | Repository overview | Candidate speech pipeline; streaming/deployment behavior needs separate qualification |
| S31 | [Gymnasium basic usage](https://gymnasium.farama.org/introduction/basic_usage/) | Official project documentation | Environment API sections | Environment-step and episode semantics; no claim about RL algorithm efficiency |

## Evidence and design boundaries

The sources support the existence and diversity of the mechanisms. The five-family selection, 17 case groups, starting tensor sizes, budget caps and proposed deletion tolerances are this study's design choices. They remain subject to pilot validation.

The natural anchors are chosen to make preparation manageable. They do not span all languages, images, graph types or tabular distributions. Synthetic contrasts isolate properties but cannot independently establish task quality. A trained reference artifact is required for every natural task-performance claim.

The strongest directly relevant reduction evidence here is AIBench's purpose-specific subset construction. Its historical cost reduction is not transferred to this design. Contemporary benchmark additions are used to identify gaps and extension triggers, rather than to claim that a current industrial suite is minimal.

No empirical redundancy, hardware coverage percentage or benchmark runtime has been measured in this package. The structured coverage fields explicitly remain candidate mappings, and the selector's numerical example is synthetic.
