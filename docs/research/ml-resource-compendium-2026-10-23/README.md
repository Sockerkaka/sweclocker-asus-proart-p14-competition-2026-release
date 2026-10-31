# ML resource bottlenecks: research compendium and benchmark catalogue

Research date: 23 October 2026. This is a literature synthesis and proposed experimental programme, not a set of measurements taken on this computer.

Start with [the compendium](compendium.md). Use [the experiment catalogue](experiment-catalogue.md) to turn its findings into tests, and [the run-record template](run-record-template.json) to structure results.

The package contains approximately 11,700 words across the compendium and experiment guide, 18 workload categories, 15 bottleneck categories, 60 proposed experiments, and 12 detailed recipes. The [machine-readable experiment catalogue](experiment-catalogue.json) contains the same 60 cases. The [source index](source-index.json) lists 64 distinct source URLs used in the compendium; some URLs refer to different views of the same paper.

Suggested reading order: compendium sections 1–4 for the taxonomy and units; 5–6 for model and hardware coverage; 7 for published optimization evidence; 8–9 for datasets and software; 10–13 for benchmark methodology and implementation priorities.

The compendium separates published experiments, vendor specifications, analytical estimates, and proposed experiments. Historical experiments explain mechanisms; they are not current hardware rankings. Recent preprints are identified as such. Links go to primary papers, official project documentation, or hardware manufacturers.

Scope includes classical ML, neural networks, language and multimodal systems, retrieval, scientific ML, training, inference, post-training, data pipelines, and distributed execution. It covers CPU, GPU, NPU, unified memory, GDDR, HBM, storage, networking, power, and deployment conditions.

No models or datasets were downloaded and no costly benchmark jobs were launched. The proposed cases need version-pinned models, datasets, software, and quality gates before execution.
