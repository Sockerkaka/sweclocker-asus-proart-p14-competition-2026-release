# Quality-preserving ML optimizations

Research cutoff: 24 October 2026. This study adds a quality and correctness layer to the [bottleneck-transition catalogue](../bottleneck-transitions-2026-10-23/README.md) and [dataset-properties study](../dataset-properties-2026-10-24/README.md).

The central rule is: **admit configurations through a declared quality gate before ranking their performance**. Faster execution, fewer tokens, lower FLOPs, and smaller memory use do not independently establish an improvement.

The package contains approximately 10,400 words across the report, evidence tables, protocols and ledger, with 24 optimization families, 38 primary sources and 16 proposed protocols.

- [Research report](report.md): preservation guarantees, evidence synthesis, hardware implications, measurement boundaries, statistical gates, and interactions.
- [Optimization evidence tables](evidence-tables.md): 24 optimization families, with prerequisites, quality effects, overhead, and failure cases.
- [Benchmark protocols](experiments.md): 16 proposed experiments designed to expose both wins and regressions.
- [Source ledger](evidence-ledger.md): primary sources, inspection depth, and limits of applicability.
- [Machine-readable optimization catalogue](optimization-catalogue.json) and [source index](source-index.json).
- [Experiment index](experiment-index.json): protocol-to-optimization mappings.
- [Blank evaluation record](evaluation-record-template.json): quality gates, costs, failures, and evidence needed before declaring a win.
- [Analytical examples](analytical-examples.json) and [builder/validation script](build_catalogue.py).

This is a targeted literature synthesis, not an exhaustive systematic review or a new experimental evaluation. Published measurements, documentation, analytical illustrations, and proposed tests are distinguished. No models or datasets were downloaded, and no hardware performance measurements were made. Unknown values in the evaluation record remain null.

Start with report sections 1–3 and the evidence tables. For implementation, use the benchmark protocols and evaluation record together: the table describes an optimization family; a completed record establishes whether one particular configuration qualifies on one particular workload.

[Validation](validation-summary.json) passed for JSON parsing, catalogue counts, source identifiers, cross-study property/transition mappings, local file links, and analytical arithmetic. These checks do not certify external source claims, statistical power, or hardware performance. The builder uses only Python's standard library and regenerates the structured artifacts from the editable tables.
